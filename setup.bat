# Create necessary directories
mkdir logs 2>nul
mkdir templates 2>nul

echo.
echo ====================================
echo TechPulse Agent - Quick Setup
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment already exists
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [OK] All dependencies installed successfully!
echo.

REM Check if .env exists
if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env >nul
    echo [IMPORTANT] Please edit .env file with your API keys!
    echo.
) else (
    echo [OK] .env file already exists
)

echo ====================================
echo Setup Complete!
echo ====================================
echo.
echo Next steps:
echo 1. Edit .env file with your API keys
echo 2. Run: python src\main.py --mode validate
echo 3. Test: python src\main.py --mode test
echo 4. Run: python src\main.py --mode manual
echo.
echo See SETUP_GUIDE.md for detailed instructions
echo.

pause
