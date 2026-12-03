@echo off
cd /d "%~dp0"
py -3.12 -m pip install --upgrade pip
py -3.12 -m pip install -r requirements-desktop.txt
py -3.12 desktop_app.py
pause
