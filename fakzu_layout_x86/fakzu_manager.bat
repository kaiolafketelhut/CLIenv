@echo off
TITLE fakzu - SPS Inertia Firmware & Connectivity (x86) [Store ID: 9NLTBC4VRF33]
echo ======================================================================
echo fakzu - SPS Inertia Firmware & Connectivity Suite [X86]
echo Store ID: 9NLTBC4VRF33 ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    echo [INFO] Loading firmware/SPS payload: %1
    python3 inertia_sps.py "%~1"
) else (
    python3 inertia_sps.py
)
echo.
cmd.exe /k
