@echo off
cd /d %~dp0
TITLE oeneyeOS - QEMU Clone Hypervisor (x86) [Store ID: 9P5RS550FW4L]
echo ======================================================================
echo oeneyeOS QEMU Clone & Virtualization Hypervisor [X86]
echo Store ID: 9P5RS550FW4L ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    echo [INFO] Booting image payload: %1
    python3 qemu_emulator.py "%~1"
) else (
    python3 qemu_emulator.py
)
echo.
cmd.exe /k
