@echo off
chcp 65001
cls

echo [94m[CONFIRM][0m жду подтверждений снизу в виде нажатия клавишы
pause

echo [96m[INFO][0m запускаем...
echo [92m[SUCCESS][0m готово! прога запущена

".venv\Scripts\python.exe" "main.py"