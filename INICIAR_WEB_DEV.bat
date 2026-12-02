
@echo off
title ROTA IFSP - Modo Desenvolvimento
cd /d "%~dp0"

echo =====================================
echo       ROTA IFSP - DESENVOLVIMENTO
echo =====================================
echo.
echo Iniciando servidor Django...
echo.

runtime\python\python.exe -s manage.py runserver 127.0.0.1:8000

pause
