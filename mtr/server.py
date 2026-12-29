import hashlib
import json
import os
from contextlib import contextmanager
from pathlib import Path
import sqlite3
import uuid
from typing import Literal
from threading import BoundedSemaphore
from fastapi import FastAPI, HTTPException, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict
from .capture import capture, PAGES, ROOT

app = FastAPI(title="PatternLens · MTR")
worker = BoundedSemaphore(1)


@contextmanager
def database():
    db = sqlite3.connect(os.environ.get("PATTERNLENS_DB", str(ROOT/"reviews.sqlite")), timeout=10)
    db.row_factory = sqlite3.Row
    try:
        with db:
            db.executescript("""
            CREATE TABLE IF NOT EXISTS jobs(
              id TEXT PRIMARY KEY, url TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP,
              status TEXT, png BLOB, payload TEXT, digest TEXT);
            CREATE TABLE IF NOT EXISTS reviews(
              seq INTEGER PRIMARY KEY, job TEXT, finding INTEGER, decision TEXT,
              created TEXT DEFAULT CURRENT_TIMESTAMP);
            """)
            yield db
    finally:
        db.close()


class Job(BaseModel):
    model_config = ConfigDict(extra="forbid")
    url: str


class Review(BaseModel):
    finding: int
    decision: Literal["Accept","Reject","Uncertain"]


@app.get("/api/pages")
def pages():
    return list(PAGES)


@app.get("/api/jobs")
def history():
    with database() as db:
        return [dict(r) for r in db.execute("SELECT id,url,status,created FROM jobs ORDER BY rowid DESC LIMIT 50")]


def load(db, key):
    row = db.execute("SELECT * FROM jobs WHERE id=?", (key,)).fetchone()
    if row is None:
        raise HTTPException(404,"Unknown capture")
    if row["status"] != "Complete":
        raise HTTPException(409,"Capture failed. Check the Chromium installation and retry.")
    if hashlib.sha256(row["png"] + row["payload"].encode()).hexdigest() != row["digest"]:
        raise HTTPException(409,"Stored evidence has changed")
    return row


@app.get("/api/jobs/{key}")
def result(key: str):
    with database() as db:
        row = load(db,key)
        log = db.execute("SELECT seq,finding,decision,created FROM reviews WHERE job=? ORDER BY seq",(key,))
        return dict(id=key,created=row["created"],digest=row["digest"],reviews=[dict(r) for r in log],
                    **json.loads(row["payload"]))


@app.post("/api/jobs", status_code=201)
def analyze(job: Job):
    if job.url not in PAGES:
        raise HTTPException(422,"Choose one approved local demo URL.")
    if not worker.acquire(blocking=False):
        raise HTTPException(429,"Capture in progress")
    try:
        key = uuid.uuid4().hex
        try:
            png, regions, findings = capture(job.url)
        except Exception as exc:
            with database() as db:
                db.execute("INSERT INTO jobs(id,url,status) VALUES(?,?,'Failed')",(key,job.url))
            raise HTTPException(503,"Capture failed. Check Chromium and the fixture.") from exc
        payload = json.dumps(dict(url=job.url,regions=regions,findings=findings,method="local-rules-v1"))
        digest = hashlib.sha256(png+payload.encode()).hexdigest()
        with database() as db:
            db.execute("INSERT INTO jobs(id,url,status,png,payload,digest) VALUES(?,?,'Complete',?,?,?)",
                       (key,job.url,png,payload,digest))
        return result(key)
    finally:
        worker.release()


@app.get("/api/jobs/{key}/image")
def image(key: str):
    with database() as db:
        return Response(load(db,key)["png"], media_type="image/png")


@app.post("/api/jobs/{key}/reviews")
def review(key: str, entry: Review):
    with database() as db:
        row = load(db,key)
        if not 0 <= entry.finding < len(json.loads(row["payload"])["findings"]):
            raise HTTPException(422,"Unknown finding")
        db.execute("INSERT INTO reviews(job,finding,decision) VALUES(?,?,?)",(key,entry.finding,entry.decision))
    return result(key)


@app.get("/api/jobs/{key}/export")
def export(key: str):
    import base64
    data=result(key)
    data["screenshot_png_base64"]=base64.b64encode(image(key).body).decode()
    return Response(json.dumps(data,indent=2),media_type="application/json",
                    headers={"Content-Disposition":f'attachment; filename="patternlens-{key}.json"'})


dist=ROOT/"frontend"/"dist"
if dist.is_dir():
    app.mount("/",StaticFiles(directory=dist,html=True),name="ui")
