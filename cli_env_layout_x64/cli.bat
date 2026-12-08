@echo off
TITLE CLIenv — 64-bit Boot Box Launcher (x64) [Store ID: 9NBNTWPZQF7R]
echo ========================================================
echo CLIenv 64-bit Boot Box Launcher [X64 Runtime]
echo Store ID: 9NBNTWPZQF7R ^| Publisher: Kai Olaf Ketelhut
echo ========================================================
echo Workspace: %CD%
echo Architecture: %PROCESSOR_ARCHITECTURE%
if "%PROCESSOR_ARCHITECTURE%"=="AMD64" (
    echo [INFO] Running on native 64-bit host with 32/64 app compatibility layer.
) else (
    echo [INFO] Running on 32-bit (x86) host environment.
)
echo.
cmd.exe /k
