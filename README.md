# PatternLens · Midterm prototype

**Development of a Multimodal AI System for Detecting Deceptive Design Patterns in Web Applications**

Zaki Sadaqatzada (SE-2402) and Akbar Khalili (SE-2409) · Astana IT University  
Supervisor: Ахметжанова Шынар Егеубаевна

[Midterm evidence](docs/mtr/) · [Actions](https://github.com/zakidev-369/DP_Project/actions/workflows/mtr.yml) · [PA2 records](docs/pa2/) · [AI assistance](docs/ai-log.md)

This branch runs a real browser against five synthetic HTML documents. It measures visible control geometry, pixels and wording. A rule match is a review candidate. The project has no trained classifier or measured classification accuracy at this stage. No third-party website is fetched. Do not paste personal data.

## Windows quick start

Install Python 3.12 and Node.js 22.12 or later in the 22 series, including npm. Download this branch as ZIP and extract it to a short, writable path such as C:\PatternLens. Open the folder containing this README. Double-click **Start-PatternLens.cmd**. The first run needs internet, builds the UI and runs both test suites before opening the page. Keep the terminal open. Press Ctrl+C to stop. Future runs reuse the setup. The printed address changes if port 8000 is busy.

After source or dependency changes run `.\Start-PatternLens.cmd setup` in PowerShell. For tests without opening a browser window use `.\Start-PatternLens.cmd verify`. If setup fails, copy the first error. Avoid re-extracting over a working demo before the defense. Rehearse with Wi-Fi off after the initial setup.

## Windows 11 · PowerShell

Install Git, Python 3.12 and Node.js 22 with npm. Initial setup requires internet. Use a new directory for a clean checkout.

```powershell
git clone --branch mtr-prototype --single-branch https://github.com/zakidev-369/DP_Project.git PatternLens-MTR
cd PatternLens-MTR
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r mtr/requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
npm.cmd --prefix mtr/frontend install
npm.cmd --prefix mtr/frontend run build
.\.venv\Scripts\python.exe -m pytest -v mtr/tests
node --test mtr/tests/fixtures.test.mjs
.\.venv\Scripts\python.exe -m uvicorn mtr.server:app --host 127.0.0.1 --port 8000
```

Open **http://127.0.0.1:8000**. API documentation is at /docs. Stop with Ctrl+C. On subsequent runs only the last command is needed. If PowerShell cannot find py, use the Python 3.12 executable. No activation script or administrator session is required.

## macOS or Linux

From the branch root:

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r mtr/requirements.txt
python -m playwright install chromium
npm --prefix mtr/frontend install
npm --prefix mtr/frontend run build
node --test mtr/tests/fixtures.test.mjs
python -m pytest -v mtr/tests
python -m uvicorn mtr.server:app --host 127.0.0.1 --port 8000
```

On a fresh Ubuntu 24.04 runner use `python -m playwright install --with-deps chromium` for OS dependencies. The UI is served by FastAPI after the build. If / returns 404, rebuild from the repository root and restart the server. If the capture fails, install Chromium with the same virtual environment. For a port conflict use --port 8001. Keep the app on loopback. It is a single-user prototype with no access control.

## Live demo

1. Select **cookies** and analyze. Chromium opens a virtual demo.test URL that Playwright fulfills from the local HTML file.
2. Inspect the outline over Reject all, the measured area ratio, font sizes and mean grayscale difference. These are measured again on each capture.
3. Record **Uncertain**. Reload and open the latest entry. Record **Reject**. Show both reviews and the unchanged evidence digest.
4. Export the JSON, including the original PNG as base64. Print to PDF through the browser if desired.
5. Select **balanced** and run again. The same choices now have equal visual weight. No rule should fire. Compare the two files under mtr/demo-sites. Removing the alternative button CSS override from a private copy of cookies.html has the same effect.
6. Try **newsletter**, **settings** and **tickets** for the other three cue categories.

A failed capture is distinct from a run with zero findings. Select a new example to recover. The newest 50 runs are listed. Local data stays in mtr/reviews.sqlite unless PATTERNLENS_DB is set. Keep it private. Tests use temporary databases.

## Code map

| File | Responsibility |
|---|---|
| [Frontend](mtr/frontend/src/main.tsx) | Capture selection, evidence overlay, history, review and export |
| [Capture](mtr/capture.py) | Exact fixture registry, interception, visible DOM, 1366 × 768 screenshot |
| [Detection](mtr/detect.py) | Explainable text rules and visual comparison |
| [API](mtr/server.py) | Local routes, SQLite persistence, append-only review history and hash checks |
| [Tests](mtr/tests/) | Fixture checks, browser, API, integrity and end-to-end workflow |
| [CI](.github/workflows/mtr.yml) | Build and test on push, save results and screenshot |
| [Earlier demo](prototype/index.html) | Historical pre-defense simulation only |

The MTR implements one bounded scenario. The earlier PA2 public-page alignment gate, dataset and model comparison remain open. An arbitrary public URL, a mobile UI or an authenticated session is outside this build. The dataset evaluator and ZIP bundle specified in PA2 are future work. The prototype exports JSON. Never treat a rule hit as evidence of intent or legal noncompliance.

## Earlier PA2 material

[Design review and outstanding work](docs/pa2/README.md) · [Report](docs/pa2/report/DP_PA2_Report.pdf) · [Tested alignment probe](docs/pa2/F/) · [Sprint plan](docs/pa2/G-plan.md)

The controlled probe aligned 20 synthetic fixtures. The field experiment and model evaluation are pending. Keep all real captures and private manifests out of Git.

