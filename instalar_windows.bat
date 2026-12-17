@echo off
setlocal
cd /d "%~dp0"
echo ==========================================
echo COMBI-TEST LAB - Instalacion para Windows
echo ==========================================
python --version
if errorlevel 1 (
  echo ERROR: Python no esta instalado o no esta en PATH.
  echo Instale Python 3.10 o superior y marque "Add Python to PATH".
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  python -m venv .venv
  if errorlevel 1 goto error
)
call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
if errorlevel 1 goto error
pip install -r requirements.txt
if errorlevel 1 goto error
echo.
echo Instalacion completada. Para iniciar, ejecute iniciar_windows.bat.
pause
exit /b 0
:error
echo.
echo Ocurrio un error durante la instalacion. Revise la conexion y Python.
pause
exit /b 1
