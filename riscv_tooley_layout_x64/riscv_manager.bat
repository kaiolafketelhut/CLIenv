@echo off
TITLE RISC-V Tooley - Bare-Metal Development Kit (x64) [Store ID: 9NK7B2TLRWXL]
echo ======================================================================
echo RISC-V Tooley - Bare-Metal Assembly & C Development Kit [X64]
echo Store ID: 9NK7B2TLRWXL ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    echo [INFO] Loading RISC-V source: %1
) else (
    echo [INFO] Loaded default templates: main.s and main.c
)
echo.
cmd.exe /k
