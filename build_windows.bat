@echo off
setlocal
cd /d "%~dp0"
py -3 -m pip install --upgrade pyinstaller
if errorlevel 1 exit /b 1
py -3 -m PyInstaller --noconfirm --clean --onefile --windowed --name RemontyashGame game.py
if errorlevel 1 exit /b 1
echo.
echo Build complete: dist\RemontyashGame.exe
pause
