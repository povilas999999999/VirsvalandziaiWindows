@echo off
echo ================================================
echo   VIRSVALANDZIAI - Backend Server Paleidimas
echo ================================================
echo.

echo Tikriname .env faila...
if not exist .env (
    echo KLAIDA: .env failas nerastas!
    echo Prasome sukurti .env faila su MongoDB ir Gmail nustatymais
    pause
    exit /b 1
)

echo.
echo Paleidziame FastAPI serveri...
echo Backend URL: http://localhost:8001
echo API Documentation: http://localhost:8001/docs
echo.
echo SVARBU: Palikite si langa atidaryta!
echo Noredami sustabdyti - paspauskite Ctrl+C
echo.
echo ================================================
echo.

python server.py

if errorlevel 1 (
    echo.
    echo KLAIDA: Nepavyko paleisti serverio!
    echo Patikrinkite ar MongoDB URL teisingas .env faile
    pause
)

pause