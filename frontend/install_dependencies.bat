@echo off
REM ========================================
REM Overtime Tracker - Windows Setup
REM ========================================

echo.
echo ========================================
echo   Overtime Tracker Windows Setup
echo ========================================
echo.

REM Check if Node.js is installed
where node >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Node.js is not installed!
    echo.
    echo Please install Node.js from: https://nodejs.org/
    echo Download the LTS version and restart this script.
    pause
    exit /b 1
)

echo [OK] Node.js is installed
node --version

REM Check if npm is installed
where npm >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] npm is not installed!
    pause
    exit /b 1
)

echo [OK] npm is installed
npm --version

echo.
echo ========================================
echo   Installing Dependencies...
echo ========================================
echo.

REM Install dependencies
echo Installing npm packages (this may take 2-5 minutes)...
call npm install

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Failed to install dependencies!
    echo.
    echo Troubleshooting:
    echo 1. Check your internet connection
    echo 2. Try running as Administrator
    echo 3. Delete node_modules folder and try again
    pause
    exit /b 1
)

echo.
echo [OK] Dependencies installed successfully!

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Run create_env.bat to create .env file
echo 2. Run start_server.bat to start the app
echo.
pause
