@echo off
echo ================================================
echo   VIRSVALANDZIAI - Frontend Dependencies Install
echo ================================================
echo.

echo Tikriname Node.js...
node --version
if errorlevel 1 (
    echo KLAIDA: Node.js nerastas!
    echo Prasome idiegti Node.js 18+ is https://nodejs.org/
    pause
    exit /b 1
)

echo.
echo Tikriname npm...
npm --version
if errorlevel 1 (
    echo KLAIDA: npm nerastas!
    pause
    exit /b 1
)

echo.
echo Diegiame npm paketus...
echo (Tai gali uztrukti kelias minutes...)
echo.
npm install

if errorlevel 1 (
    echo.
    echo KLAIDA: Nepavyko idiegti paketu!
    echo Pabandykite issitinti node_modules ir bandyti dar karta:
    echo   rmdir /s /q node_modules
    echo   npm install
    pause
    exit /b 1
)

echo.
echo ================================================
echo   Visi paketai sekmingai idiegti!
echo ================================================
echo.
echo Dabar galite paleisti frontend su: start_frontend.bat
echo.
pause