@echo off
cd /d "%~dp0"
echo Installing multiplayer server requirements...
py -m pip install -r requirements.txt
if errorlevel 1 (
  echo Could not install dependencies. Check Python installation and your Internet connection.
  pause
  exit /b 1
)
echo Starting the Disease Surveillance multiplayer server...
py server.py
pause
