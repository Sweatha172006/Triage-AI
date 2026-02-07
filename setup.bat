@echo off
REM Smart Triage AI - Setup Script for Windows

echo.
echo ====================================
echo Smart Triage AI - Setup & Run
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Creating virtual environment...
if not exist venv (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)

echo.
echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [3/4] Installing dependencies...
pip install -r requirements.txt

echo.
echo [4/4] Preprocessing dataset...
python preprocess_data.py

echo.
echo ====================================
echo Setup Complete!
echo ====================================
echo.
echo To start the Smart Triage AI application:
echo   Run: python app.py
echo.
echo Then open http://localhost:5000 in your browser
echo.
echo For demo test login:
echo   Email: demo@test.com
echo   Password: demo123
echo.
pause
