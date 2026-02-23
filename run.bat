@echo off
REM Batch file to start all services (Windows)

echo Starting Blockchain Signature Verification System...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH!
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

REM Check if MongoDB is running
mongosh --eval "db.adminCommand('ping')" >nul 2>&1
if errorlevel 1 (
    echo Warning: MongoDB might not be running!
    echo Starting MongoDB...
    start mongod
    timeout /t 5
)

REM Create virtual environment if it doesn't exist
if not exist "backend\venv" (
    echo Creating virtual environment...
    cd backend
    python -m venv venv
    cd ..
)

REM Activate virtual environment
call backend\venv\Scripts\activate.bat

REM Install requirements if not already installed
echo Checking dependencies...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r backend\requirements.txt
)

REM Ask user what to start
echo.
echo What would you like to start?
echo 1. Start all services (Backend + Frontend)
echo 2. Start Backend only
echo 3. Start Frontend only
echo 4. Run diagnostics
echo 5. Train model
echo 6. Exit
echo.

set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" (
    echo Starting all services...
    start "Flask Backend" python backend\app.py
    timeout /t 3
    start "Frontend Server" cmd /k "cd frontend && python -m http.server 8000"
    echo.
    echo Services started!
    echo Backend: http://localhost:5000
    echo Frontend: http://localhost:8000
    pause
) else if "%choice%"=="2" (
    echo Starting backend...
    python backend\app.py
) else if "%choice%"=="3" (
    echo Starting frontend...
    cd frontend
    python -m http.server 8000
) else if "%choice%"=="4" (
    echo Running diagnostics...
    python backend\utils.py --diagnostics
    pause
) else if "%choice%"=="5" (
    echo Training model...
    python backend\train.py
    pause
) else if "%choice%"=="6" (
    echo Exiting...
    exit /b 0
) else (
    echo Invalid choice!
    pause
)

pause
