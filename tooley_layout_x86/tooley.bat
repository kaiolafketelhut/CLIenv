@echo off
TITLE Tooley - Oeneye CLI & HOAI Software (x86) [Store ID: 9N61PL3D2QP5]
echo ======================================================================
echo Tooley - Oeneye CLI & HOAI Architectural Services Software [X86]
echo Store ID: 9N61PL3D2QP5 ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    echo [INFO] Processing project payload: %1
) else (
    echo [INFO] No payload supplied. Launching Tooley Oeneye & HOAI Console.
)
echo.
cmd.exe /k
