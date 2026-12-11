@echo off
setlocal
cd /d "%~dp0"
title VietFact V6 - Ban du phong
echo.
echo  VietFact v6 - ban du phong (khong can FastAPI/uvicorn)
echo  Dan URL Remote GPU (https://xxxx.trycloudflare.com) roi Enter.
echo  Bo trong + Enter neu chi xem ket qua da luu.
echo.
set "REMOTE="
set /p REMOTE=URL GPU:
where python >nul 2>nul
if errorlevel 1 (
  echo Khong tim thay Python. Mo truc tiep tep VietFact_Backup.html.
  start "" "%~dp0VietFact_Backup.html"
  pause
  exit /b 0
)
if defined REMOTE (
  python server.py --open --remote-url "%REMOTE%"
) else (
  python server.py --open
)
if errorlevel 1 (
  echo.
  echo Server loi. Mo truc tiep tep VietFact_Backup.html de xem du lieu da luu.
  start "" "%~dp0VietFact_Backup.html"
  pause
)
