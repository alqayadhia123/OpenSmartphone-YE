@echo off
setlocal
set PYTHONPATH=src
python -m unittest discover -s tests -v
if errorlevel 1 exit /b 1
python scripts/check_docs.py
if errorlevel 1 exit /b 1
