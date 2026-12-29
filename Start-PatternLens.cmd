@echo off
setlocal
cd /d "%~dp0"
set "PY=.venv\Scripts\python.exe"
if /i "%~1"=="verify" goto setup
if /i "%~1"=="setup" goto setup
if exist ".venv\patternlens.ready" if exist "%PY%" if exist "mtr\frontend\dist\index.html" goto launch
:setup
echo PatternLens initial setup. Internet, Python 3.12 and Node.js 22.12+ are required.
node -e "const [a,b]=process.versions.node.split('.').map(Number);process.exit(a>22||(a===22&&b>=12)?0:1)" || goto fail
if exist "%PY%" goto packages
python -c "import sys;sys.exit(sys.version_info[:2] != (3,12))" >nul 2>&1
if errorlevel 1 goto launcher
python -m venv .venv || goto fail
goto packages
:launcher
py -3.12 -m venv .venv || goto fail
:packages
if exist ".venv\patternlens.ready" del ".venv\patternlens.ready"
"%PY%" -m pip install -r mtr\requirements.txt || goto fail
"%PY%" -m playwright install chromium || goto fail
if exist "mtr\frontend\package-lock.json" goto locked
call npm.cmd --prefix mtr/frontend install || goto fail
goto build
:locked
call npm.cmd --prefix mtr/frontend ci || goto fail
:build
call npm.cmd --prefix mtr/frontend run build || goto fail
node --test mtr/tests/fixtures.test.mjs || goto fail
"%PY%" -m pytest -v mtr/tests || goto fail
"%PY%" -m mtr.launch --check || goto fail
echo OK>".venv\patternlens.ready"
if /i "%~1"=="verify" exit /b 0
:launch
"%PY%" -m mtr.launch || goto fail
exit /b 0
:fail
echo Setup or startup failed. Read the first error above and check README.md.
if /i not "%~1"=="verify" pause
exit /b 1
