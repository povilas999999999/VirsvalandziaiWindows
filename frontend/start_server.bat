@echo off
REM ========================================
REM Start Overtime Tracker Server
REM ========================================

echo.
echo ========================================
echo   Starting Overtime Tracker...
echo ========================================
echo.

cd frontend

REM Check if .env exists
if not exist .env (
    echo [ERROR] .env file not found!
    echo Please run create_env.bat first.
    pause
    exit /b 1
)

echo [OK] Environment file found
echo.
echo Starting Expo server...
echo.
echo ========================================
echo   IMPORTANT:
echo   1. QR code will appear below
echo   2. Open Expo Go app on your iPhone
echo   3. Scan the QR code
echo   4. Keep this window open!
echo ========================================
echo.

REM Start Expo with tunnel (for iPhone access)
call npx expo start --tunnel

cd ..
