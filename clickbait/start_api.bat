@echo off
REM Windows batch script to start the Clickbait Detection API

echo ========================================
echo Clickbait Detection API
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

echo Starting API server...
echo.
echo API will be available at:
echo   - http://localhost:8003
echo   - http://localhost:8003/docs
echo.
echo Press Ctrl+C to stop the server
echo.

python run.py

pause


