@echo off
setlocal
if "%~1"=="" (
  echo Usage: scripts\export_fabrication.bat path\to\board.kicad_pcb [--confirm-visual-review]
  exit /b 2
)
python scripts\export_fabrication.py %*
exit /b %ERRORLEVEL%
