@echo off

REM Ruta del proyecto
cd /d C:\Projects\django-lubresrl

REM Activar entorno virtual
call .lubre\Scripts\activate.bat >nul 2>&1

REM Iniciar Django SIN heredar la consola
start "" /B python manage.py runserver 192.168.20.253:8081

REM Esperar a que el servidor esté listo
:WAITLOOP
timeout /t 2 >nul

curl --silent --head http://192.168.20.253:8081/ >nul 2>&1
if %errorlevel%==0 (
    goto END
) else (
    goto WAITLOOP
)

:END
REM Cerrar el BAT definitivamente
exit /B
