@echo off
echo Apni ElevenChime key copy karo, is window me RIGHT CLICK karo (paste), phir Enter dabao.
echo.
set /p KEY=Key:
if /i not "%KEY:~0,3%"=="ec-" (
    echo.
    echo Galat: key "ec-" se shuru honi chahiye. File dobara chalao.
    pause
    exit /b 1
)
setx ELEVENCHIME_API_KEY "%KEY%"
echo.
echo Ho gaya. Ab Claude me likho: set kar di
pause
