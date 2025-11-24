@echo off
REM Quick run script for TechPulse Agent

echo.
echo ====================================
echo TechPulse Agent - Running...
echo ====================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the agent
python src\main.py --mode manual

echo.
echo Done!
pause
