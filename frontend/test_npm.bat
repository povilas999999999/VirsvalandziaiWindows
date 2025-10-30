@echo off
echo ========================================
echo   Overtime Tracker - SUPER DEBUG
echo ========================================
echo.
echo Testing Node.js and npm...
echo.

where node
echo.
where npm
echo.

node --version
echo.
npm --version
echo.

echo.
echo If you see versions above, Node.js is installed correctly.
echo If you see errors, Node.js is NOT installed or not in PATH.
echo.
echo Press any key to continue to start server...
pause
echo.
echo Starting server...
echo.

npm start -- --tunnel

echo.
echo Server stopped or failed.
pause
