@echo off
:: OTP & Password Generator - Run batch
:: -----------------------------------------
:: Launch the Python Tkinter application
:: -----------------------------------------

:: Change to the script's directory
cd "%~dp0"

:: Verify Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH.
    pause
    exit /b 1
)

:: Run the application
echo.
echo starting OTP & Password Generator...
python main.py
echo.