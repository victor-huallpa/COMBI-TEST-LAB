@echo off
cd /d "%~dp0\.."
if not exist ".venv\Scripts\activate.bat" (
  echo Primero ejecute instalar_windows.bat
  pause
  exit /b 1
)
call ".venv\Scripts\activate.bat"
python experimentos\run_all.py
pause
