@echo off

REM Ruta del proyecto
cd C:\Projects\django-lubresrl

REM Activar entorno virtual
call .lubre\Scripts\activate.bat

REM Iniciar servidor Django en ventana minimizada (independiente)
start "" /MIN python manage.py runserver 192.168.20.253:8081

echo Esperando a que el servidor esté listo...

:WAITLOOP
timeout /t 2 >nul

REM Usar curl para probar la conexión (si no está instalado, podés usar PowerShell Invoke-WebRequest)
curl --silent --head http://192.168.20.253:8081/ >nul 2>&1
if %errorlevel%==0 (
    echo Servidor Django activo y listo.
    goto END
) else (
    echo Esperando servidor...
    goto WAITLOOP
)

:END
echo Cerrando consola.
exit