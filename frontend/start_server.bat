@echo off
REM ========================================
REM Start Overtime Tracker Server - FINAL
REM ========================================

echo.
echo ========================================
echo   Starting Overtime Tracker...
echo ========================================
echo.

REM Check if .env exists
if not exist .env (
    echo [ERROR] .env file not found!
    echo Please run create_env.bat first.
    pause
    exit /b 1
)

echo [OK] Environment file found

REM Check if node_modules exists
if not exist node_modules (
    echo [ERROR] node_modules not found!
    echo Please run install_dependencies.bat first.
    pause
    exit /b 1
)

echo [OK] Dependencies found
echo.
echo ========================================
echo   IMPORTANT - READ CAREFULLY:
echo.
echo   1. Make sure iPhone and Windows are on
echo      THE SAME WiFi network
echo.
echo   2. QR code will appear below in 10-20 sec
echo.
echo   3. Open Expo Go app on iPhone
echo.
echo   4. Scan the QR code
echo.
echo   5. Keep this window open!
echo.
echo   Backend is on Railway (works globally):
echo   Railway handles emails, overtime, etc.
echo ========================================
echo.

REM Start Expo without tunnel (faster, more reliable)
npx expo start

pause
