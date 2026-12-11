@echo off
setlocal
cd /d "%~dp0"
title VietFact V6 - Local Demo
if not exist ".venv-demo\Scripts\python.exe" (
  echo Tao moi truong Python cho app...
  python -m venv .venv-demo
  if errorlevel 1 goto fail
)
echo Kiem tra/cai thu vien cho app...
".venv-demo\Scripts\python.exe" -m pip install -r demo\requirements.txt
if errorlevel 1 goto fail
echo Mo VietFact V6 tai http://127.0.0.1:8765
".venv-demo\Scripts\python.exe" -m demo.run --open
if errorlevel 1 goto fail
goto end
:fail
echo.
echo Khong khoi dong duoc. Xem README.md va demo\README.md.
pause
:end
