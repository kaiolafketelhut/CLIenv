@echo off
TITLE HTML Href Composer (x64) [Store ID: 9NWDNXL8SBVG]
echo ======================================================================
echo HTML Href Composer - Link & Anchor Composition Tool [X64]
echo Store ID: 9NWDNXL8SBVG ^| Author: atzek@mishua ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    python3 composer_engine.py "%~1"
) else (
    python3 composer_engine.py
)
echo.
cmd.exe /k
