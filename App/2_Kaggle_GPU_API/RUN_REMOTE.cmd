@echo off
setlocal
cd /d "%~dp0"
title VietFact V6 - Remote Kaggle GPU
if not exist ".venv-demo\Scripts\python.exe" (
  echo Chua co moi truong app. Hay chay RUN_DEMO.cmd mot lan truoc.
  pause
  exit /b 1
)
set "REMOTE_URL="
set /p "REMOTE_URL=Dan URL Kaggle trycloudflare (https://...trycloudflare.com): "
if "%REMOTE_URL%"=="" (
  echo Chua nhap URL.
  pause
  exit /b 1
)
echo Mo app local va ket noi Remote GPU Kaggle...
".venv-demo\Scripts\python.exe" -m demo.run --remote-url "%REMOTE_URL%" --open
if errorlevel 1 pause
