@echo off
cd /d "%~dp0"
echo SESAME OLED DIAGNOSTIC - no flashing, no motor movement.
echo Keep battery disconnected. Close other serial monitors.
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\Oled-Diagnose.ps1"
pause
