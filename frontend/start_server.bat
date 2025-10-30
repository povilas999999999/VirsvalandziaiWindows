@echo off
REM ========================================
REM Start Overtime Tracker Server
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

REM If above fails, show error
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Failed to start Expo server!
    echo.
    echo Troubleshooting:
    echo 1. Make sure Node.js is installed
    echo 2. Try running: npm install -g expo-cli
    echo 3. Check if port 19000 is available
    pause
    exit /b 1
)
