@echo off
TITLE TooleyPNG - Content to PNG Generator (x64) [Store ID: 9NC2L13L85ND]
echo ======================================================================
echo TooleyPNG - Generate PNG Files from Presented Content [X64]
echo Store ID: 9NC2L13L85ND ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    echo [INFO] Processing input content payload: %1
) else (
    echo [INFO] No input payload supplied. Launching TooleyPNG interactive console.
)
echo.
cmd.exe /k
