@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\Upload.ps1" -Sketch sesame-hardware-check
pause
