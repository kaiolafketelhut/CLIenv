@echo off
TITLE Raspberry Pi ERP & DOS Image Runtime (x64) [Store ID: 9NZWGD297FZW]
echo ======================================================================
echo Raspberry Pi ERP Suite & MOSFETQ DOS Image Handler [X64]
echo Store ID: 9NZWGD297FZW ^| Publisher: Kai Olaf Ketelhut
echo MIME Type: application/vnd.x-mosfetq-dos-image (.ximg, .bin)
echo ======================================================================
echo Workspace: %CD%
echo Arguments: %*
if not "%~1"=="" (
    echo [INFO] Opening file payload: %1
    python3 erp_time.py "%~1"
) else (
    echo [INFO] No file payload supplied. Launching interactive ERP console.
)
echo.
cmd.exe /k
