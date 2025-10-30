@echo off
REM ========================================
REM Create Environment File
REM ========================================

echo.
echo ========================================
echo   Creating .env file...
echo ========================================
echo.

cd frontend

REM Create .env file
(
echo # Overtime Tracker - Environment Configuration
echo.
echo # Backend URL - Railway Deployment
echo EXPO_PUBLIC_BACKEND_URL=https://overtime-tracker-backend-production-3364.up.railway.app
echo.
echo # Expo Configuration
echo EXPO_USE_FAST_RESOLVER=1
) > .env

echo [OK] .env file created successfully!
echo.
echo Configuration:
type .env
echo.

cd ..

echo.
echo ========================================
echo   Environment Setup Complete!
echo ========================================
echo.
echo Next: Run start_server.bat to launch the app
echo.
pause
