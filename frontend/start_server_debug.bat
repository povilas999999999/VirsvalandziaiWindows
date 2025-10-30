@echo off
REM ========================================
REM Start Overtime Tracker Server - DEBUG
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

REM Test npm first
echo Testing npm...
npm --version
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] npm is not working!
    pause
    exit /b 1
)
echo [OK] npm version check passed
echo.

echo Starting Expo server (this may take 30-60 seconds)...
echo.
echo ========================================
echo   IMPORTANT:
echo   1. QR code will appear below
echo   2. Open Expo Go app on your iPhone
echo   3. Scan the QR code
echo   4. Keep this window open!
echo ========================================
echo.

REM Start Expo with cmd /k to keep window open
cmd /k npm start -- --tunnel
