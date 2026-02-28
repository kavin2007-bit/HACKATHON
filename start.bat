@echo off
REM Adaptive Education AI - Windows Startup Script

echo.
echo ==========================================
echo ^🎓 Adaptive Education AI - Starting...
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo. 
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo ✓ Python found

REM Check if .env file exists
if not exist ".env\.env" (
    echo ❌ .env file not found!
    echo 📋 Please create .env\.env file with your configuration
    if exist ".env.example" (
        echo.
        echo Copy the template:
        echo   copy .env.example .env\.env
    )
    pause
    exit /b 1
)

echo ✓ .env file found

REM Check if API key is set
findstr /R "sk_" ".env\.env" >nul
if errorlevel 1 (
    echo.
    echo ⚠️  WARNING: OpenAI API Key not configured!
    echo 📋 Please edit .env\.env and add your API key
    echo    Get key from: https://platform.openai.com/api-keys
    echo.
    echo Press any key to continue anyway...
    pause >nul
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo.
    echo 📦 Creating Python virtual environment...
    python -m venv venv
    if errorlevel 0 (
        echo ✓ Virtual environment created
    )
)

REM Activate virtual environment
echo 🔌 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo 📥 Installing dependencies...
pip install -r requirements_fixed.txt >nul 2>&1
if errorlevel 0 (
    echo ✓ Dependencies installed
) else (
    echo ⚠️  Some dependencies may have failed to install
)

echo.
echo ==========================================
echo 🚀 Starting Backend Server...
echo ==========================================
echo.
set PORT=%PORT%
if "%PORT%"=="" set PORT=8000

echo Server will start on: http://localhost:%PORT%
echo API Documentation: http://localhost:8000/docs
echo Frontend: http://localhost:8000/
echo.
echo To stop the server, press Ctrl+C
echo ==========================================
echo.

REM Start the backend
cd backend
python -m uvicorn main:app --host localhost --port %PORT% --reload

pause
