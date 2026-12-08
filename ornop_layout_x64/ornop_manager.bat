@echo off
TITLE ORNOP - AppxSignature.p7x Generator (x64) [Store ID: 9NTPJJTWHMH8]
echo ======================================================================
echo ORNOP - MSIX Cryptographic Package Signer & AppxSignature.p7x Tool [X64]
echo Store ID: 9NTPJJTWHMH8 ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    echo [INFO] Signing package target: %1
    python3 ornop_signer.py "%~1"
) else (
    python3 ornop_signer.py
)
echo.
cmd.exe /k
