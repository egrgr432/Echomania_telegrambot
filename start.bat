@echo off
chcp 65001 >nul
cls

for /F %%a in ('echo prompt $E^| cmd') do set "ESC=%%a"

echo %ESC%[94m[CONFIRM]%ESC%[0m жду подтверждений снизу в виде нажатия клавиши
pause

echo %ESC%[96m[INFO]%ESC%[0m запускаем...
timeout /t 1 >nul
echo %ESC%[92m[SUCCESS]%ESC%[0m готово! прога запущена

".venv\Scripts\python.exe" "main.py"