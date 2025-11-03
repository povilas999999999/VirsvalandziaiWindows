@echo off
echo ================================================
echo   VIRSVALANDZIAI - Frontend Expo Paleidimas
echo ================================================
echo.

echo Tikriname .env faila...
if not exist .env (
    echo ISPEJIMAS: .env failas nerastas!
    echo Sukursime default .env faila...
    echo EXPO_OFFLINE=1 > .env
    echo EXPO_USE_FAST_RESOLVER=1 >> .env
    echo EXPO_PUBLIC_BACKEND_URL=http://localhost:8001 >> .env
    echo.
)

echo.
echo SVARBU: 
echo 1. Patikrinkite kad backend serveris veikia (start_backend.bat)
echo 2. Atnaujinkite EXPO_PUBLIC_BACKEND_URL .env faile su teisingu URL
echo 3. Jei telefonas ir kompiuteris skirtinguose tinkluose - naudokite tunnel
echo.
echo Paleidziame Expo su tunnel...
echo (Pirmaji karta gali uzkraukti ilgiau...)
echo.
echo Bus sugeneruotas QR kodas - nuskanuokite ju Expo Go aplikacijoje
echo.
echo SVARBU: Palikite si langa atidaryta!
echo Noredami sustabdyti - paspauskite Ctrl+C
echo.
echo ================================================
echo.

npx expo start --tunnel

if errorlevel 1 (
    echo.
    echo KLAIDA: Nepavyko paleisti Expo!
    echo Pabandykite:
    echo   1. Issitinti cache: npx expo start -c --tunnel
    echo   2. Pabandyti be tunnel: npx expo start
    pause
)

pause