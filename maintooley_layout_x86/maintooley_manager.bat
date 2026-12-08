@echo off
TITLE MAINTooley Debug Utility (x86) [Store ID: 9MT0RRH1S6N9]
echo ======================================================================
echo MAINTooley - General Debug Utility [X86] - Do you want to help??
echo Store ID: 9MT0RRH1S6N9 ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    python3 debug_engine.py "%~1"
) else (
    python3 debug_engine.py
)
echo.
cmd.exe /k
