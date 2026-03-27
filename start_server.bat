@echo off
REM Startup script to run Flask app in virtual environment
echo Starting FlashBomb server...
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if activation worked
if "%VIRTUAL_ENV%"=="" (
    echo ERROR: Failed to activate virtual environment!
    echo Please run: venv\Scripts\activate.bat
    pause
    exit /b 1
)

echo Virtual environment activated: %VIRTUAL_ENV%
echo.

REM Clear Python cache
echo Clearing Python cache...
if exist app\__pycache__ rmdir /s /q app\__pycache__
if exist app\services\__pycache__ rmdir /s /q app\services\__pycache__
echo Cache cleared.
echo.

REM Start the server
echo Starting Flask server...
echo.
python app.py

pause
