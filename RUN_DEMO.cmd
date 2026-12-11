@echo off
setlocal
cd /d "%~dp0"
title VietFact V6 - Local demo
if exist ".venv-demo\Scripts\python.exe" (
  ".venv-demo\Scripts\python.exe" -m demo.run --open
) else (
  python -m demo.run --open
)
if errorlevel 1 (
  echo.
  echo Khong khoi dong duoc. Xem huong dan trong demo\README.md
  echo Cai thu vien: python -m pip install -r demo\requirements.txt
  pause
)
