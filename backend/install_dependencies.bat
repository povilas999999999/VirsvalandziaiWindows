@echo off
echo ================================================
echo   VIRSVALANDZIAI - Backend Dependencies Install
echo ================================================
echo.

echo Tikriname Python...
python --version
if errorlevel 1 (
    echo KLAIDA: Python nerastas!
    echo Prasome idiegti Python 3.9+ is https://www.python.org/downloads/
    pause
    exit /b 1
)

echo.
echo Diegiame Python bibliotekas...
echo.
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo KLAIDA: Nepavyko idiegti biblioteku!
    pause
    exit /b 1
)

echo.
echo ================================================
echo   Visos bibliotekos sekmingai idiegtos!
echo ================================================
echo.
echo Dabar galite paleisti backend su: start_backend.bat
echo.
pause