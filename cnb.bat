@echo off
setlocal
python "%~dp0scripts\build_debug.py"
exit /b %ERRORLEVEL%
