@echo off
REM Granite-4.0 WebUI Launcher for Windows

echo ========================================
echo Granite-4.0 WebUI Launcher
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Virtual environment not found!
    echo Please run: python -m venv venv
    echo Then run: venv\Scripts\activate
    echo Then run: pip install -r requirements.txt
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if dependencies are installed
python -c "import torch, transformers, fastapi" 2>nul
if errorlevel 1 (
    echo.
    echo Dependencies not found!
    echo Installing requirements...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo Failed to install dependencies!
        pause
        exit /b 1
    )
)

REM Start the application
echo.
echo Starting Granite-4.0 WebUI...
echo.
echo Access the UI at: http://localhost:8000
echo Press Ctrl+C to stop the server
echo.

REM Set PYTHONPATH to include the project directory
set PYTHONPATH=%CD%
python backend\app.py

pause
