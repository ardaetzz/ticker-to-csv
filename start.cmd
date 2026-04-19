@echo off
setlocal EnableDelayedExpansion

cd /d "%~dp0"

:: Check Python
where python >nul 2>&1
if errorlevel 1 (
    echo Python is not installed. Get it at https://www.python.org/downloads/
    pause
    exit /b 1
)

:: Check Python version (3.9+)
for /f "tokens=2 delims=." %%a in ('python --version 2^>^&1') do set PY_MINOR=%%a
if !PY_MINOR! LSS 9 (
    echo Python 3.9 or higher is required.
    pause
    exit /b 1
)

:: Create venv if missing
if not exist ".venv\" (
    echo Setting up virtual environment...
    python -m venv .venv
)

call .venv\Scripts\activate.bat

:: Install dependencies if needed
python -c "import yfinance" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt --quiet
)

python main.py %*
