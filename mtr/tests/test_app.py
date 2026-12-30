import base64
import json
import os
from pathlib import Path
import socket
import threading
import time

import pytest
import uvicorn
from fastapi.testclient import TestClient
from playwright.sync_api import sync_playwright

from mtr import server

client = TestClient(server.app)
root = "/api/jobs"
url = "https://demo.test/"
expected = {"cookies":"Visual interference","newsletter":"Confirmshaming",
            "settings":"Misleading wording","tickets":"Urgency","balanced":None}


@pytest.fixture(autouse=True)
def db(tmp_path,monkeypatch):
    monkeypatch.setenv("PATTERNLENS_DB", str(tmp_path/"test.sqlite"))


def create(site="cookies"):
    response = client.post(root,json={"url":url+site})
    assert response.status_code == 201, response.text
    return response.json()


@pytest.mark.parametrize("site",expected)
def test_browser_cases(site):
    job=create(site)
    assert [r["cue"] for r in job["findings"]] == ([expected[site]] if expected[site] else [])
    assert len(job["regions"]) == 4
    assert all(r["spread"]>0 for r in job["regions"])
    assert len(job["digest"])==64
    assert client.get(root+"/"+job["id"]+"/image").content.startswith(b"\x89PNG")


@pytest.mark.parametrize("invalid",["",None,"https://example.com",url+"cookies?foo",url+"cookies#frag",
    "file:///tmp/test","http://localhost",url+"unknown",[url+"cookies",url+"settings"],url+"cookies "+url+"tickets"])
def test_only_one_registered_url(invalid):
    assert client.post(root,json={"url":invalid}).status_code==422
    assert client.get(root).json()==[]


def test_failed_capture_is_not_clean(monkeypatch):
    def broken(_):
        raise TimeoutError
    with monkeypatch.context() as patch:
        patch.setattr(server,"capture",broken)
        assert client.post(root,json={"url":url+"balanced"}).status_code==503
    assert client.get(root).json()[0]["status"]=="Failed"
    assert not create("balanced")["findings"]


def test_review_export_and_integrity():
    job=create()
    endpoint=root+"/"+job["id"]
    for i,d in enumerate(("Accept","Reject","Uncertain"),1):
        saved=client.post(endpoint+"/reviews",json={"finding":0,"decision":d}).json()
        assert len(saved["reviews"])==i and saved["digest"]==job["digest"]
        assert saved["findings"]==job["findings"]
    for idx,d in [(-1,"Accept"),(2,"Accept"),(0,"Other")]:
        assert client.post(endpoint+"/reviews",json={"finding":idx,"decision":d}).status_code==422
    data=client.get(endpoint+"/export").json()
    assert data["reviews"]==saved["reviews"]
    assert base64.b64decode(data["screenshot_png_base64"])==client.get(endpoint+"/image").content
    with server.database() as conn:
        conn.execute("UPDATE jobs SET payload='{}'")
    assert client.get(endpoint).status_code==409


def test_unknown():
    assert client.get(root+"/none").status_code==404


@pytest.mark.parametrize("name",["cookies","newsletter","settings","tickets"])
def test_blank_pixels_do_not_trigger_text(name):
    from PIL import Image
    from io import BytesIO
    from mtr.detect import inspect_regions
    png=BytesIO()
    Image.new("RGB",(100,100),"white").save(png,format="PNG")
    text={"cookies":"Reject all","newsletter":"I prefer to miss out","settings":"Decline to opt out","tickets":"Only two seats left"}[name]
    assert not inspect_regions(png.getvalue(),[dict(box=[0,0,98,90],text=text,tag="button")])

def test_user_journey():
    from playwright.sync_api import expect
    sock=socket.socket()
    sock.bind(("127.0.0.1",0))
    port=sock.getsockname()[1]
    http=uvicorn.Server(uvicorn.Config(server.app,log_level="warning"))
    thread=threading.Thread(target=http.run,kwargs={"sockets":[sock]},daemon=True)
    thread.start()
    try:
        for _ in range(100):
            if http.started: break
            time.sleep(.05)
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            page=browser.new_page(viewport={"width":1440,"height":1000})
            page.set_default_timeout(20000)
            page.goto(f"http://127.0.0.1:{port}")
            page.locator("select").select_option(url+"cookies")
            page.get_by_text("Analyze page",exact=True).click()
            expect(page.get_by_text("Visual interference",exact=True)).to_be_visible()
            page.get_by_text("Uncertain",exact=True).click()
            expect(page.get_by_text("Decision saved.",exact=False)).to_be_visible()
            page.reload()
            page.locator(".row").first.click()
            expect(page.get_by_text("Uncertain ·",exact=False)).to_be_visible()
            expect(page.locator(".outlineBox")).to_be_visible()
            page.locator("img").evaluate("(el)=>el.decode()")
            page.screenshot(path=str(server.ROOT/"evidence"/"review.png"),full_page=True)
            with page.expect_download() as download:
                page.get_by_text("Export JSON",exact=False).click()
            assert download.value.suggested_filename.endswith(".json")
            first = json.loads(download.value.path().read_bytes())
            assert [r["decision"] for r in first["reviews"]] == ["Uncertain"]
            page.get_by_text("Reject", exact=True).click()
            expect(page.get_by_text("Reject ·", exact=False)).to_be_visible()
            with page.expect_download() as second:
                page.get_by_text("Export JSON", exact=False).click()
            final = json.loads(second.value.path().read_bytes())
            assert [r["decision"] for r in final["reviews"]] == ["Uncertain", "Reject"]
            for field in ("id", "findings", "digest", "screenshot_png_base64"):
                assert final[field] == first[field]
            page.locator("select").select_option(url+"balanced")
            page.get_by_text("Analyze page", exact=True).click()
            expect(page.get_by_text("No matching cues", exact=True)).to_be_visible()
            expect(page.locator(".outlineBox")).to_have_count(0)
            browser.close()
    finally:
        http.should_exit=True
        thread.join(5)
        sock.close()
