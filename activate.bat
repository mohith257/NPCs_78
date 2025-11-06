@echo off
echo ========================================
echo   Activating TICE Virtual Environment
echo ========================================
echo.

cd /d "%~dp0"
call venv\Scripts\activate.bat

echo.
echo ✓ Virtual environment activated!
echo.
echo You can now run:
echo   python app.py
echo.
echo To deactivate when done:
echo   deactivate
echo.
echo ========================================
