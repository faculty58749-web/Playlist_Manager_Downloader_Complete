@echo off
cd /d "%~dp0"
py -3.12 -m pip install -r requirements-desktop.txt
py -3.12 -m PyInstaller --onefile --windowed --name PlaylistManager desktop_app.py
echo.
echo EXE is available in the dist folder.
pause
