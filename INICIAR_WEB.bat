@echo off
title ROTA IFSP - Inicializador
cd /d "%~dp0"

powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0iniciar_rota.ps1"

pause
