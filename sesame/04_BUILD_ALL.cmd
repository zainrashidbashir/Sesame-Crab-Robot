@echo off
setlocal
title Sesame - Build firmware
cd /d "%~dp0"
echo SESAME S2 MINI - FIRMWARE BUILD
echo -------------------------------------------
echo Building only. No firmware will be uploaded.
echo Detailed progress will appear below.
echo Keep this window open until PASS or FAILED.
echo.
powershell.exe -NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "%~dp0scripts\Build.ps1"
if errorlevel 1 (
  echo.
  echo BUILD FAILED - see build.log in this folder.
) else (
  echo.
  echo BUILD COMPLETE - see BUILD-STATUS.txt.
)
echo.
pause
