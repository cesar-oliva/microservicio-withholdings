@echo off

echo Deteniendo servidor Django...
taskkill /F /IM python.exe /T

cd C:\Projects\django-lubresrl

call .lubre\Scripts\activate.bat

REM Ejecutar el servidor en segundo plano sin abrir nueva ventana
start "" /B python manage.py runserver 192.168.20.253:8081 >nul 2>&1

exit