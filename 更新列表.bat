@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python not found. Please install Python 3 from python.org and try again.
  pause
  exit /b 1
)
python -X utf8 update_list.py
echo.
echo Done. Press any key to close.
pause >nul
