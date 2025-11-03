@echo off
echo ================================================
echo   VIRSVALANDZIAI - Pilnas Paleidimas
echo ================================================
echo.
echo Paleidziame backend ir frontend...
echo.

REM Patikrinti ar esame root direktorijoje
if not exist backend (
    echo KLAIDA: backend/ aplankas nerastas!
    echo Prasome paleisti si skripta is C:\VirsvalandziaiWindows\ direktorijos
    pause
    exit /b 1
)

if not exist frontend (
    echo KLAIDA: frontend/ aplankas nerastas!
    echo Prasome paleisti si skripta is C:\VirsvalandziaiWindows\ direktorijos
    pause
    exit /b 1
)

echo 1. Paleidziame backend naujame lange...
start "BACKEND - Virsvalandziai" cmd /k "cd backend && start_backend.bat"

timeout /t 3 /nobreak >nul

echo 2. Paleidziame frontend naujame lange...
start "FRONTEND - Virsvalandziai" cmd /k "cd frontend && start_frontend.bat"

echo.
echo ================================================
echo   Paleidimas baigtas!
echo ================================================
echo.
echo Backend ir Frontend paleisti atskiruose languose.
echo Nuskanuokite QR koda Expo Go aplikacijoje.
echo.
echo Noredami sustabdyti - uzdarykite backend ir frontend langus
echo.
pause
