
@echo off
title ROTA IFSP - Encerramento
cd /d "%~dp0"

powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0encerrar_rota.ps1"

pause
