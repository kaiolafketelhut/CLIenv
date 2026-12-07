@echo off
TITLE OENEYEdefrag - Graphene Fixpoint 9Px (x64) [Store ID: 9PB13BMNJ52H]
echo ======================================================================
echo OENEYEdefrag - Graphene Fixpoint & Quadruple Calculation Engine [X64]
echo Store ID: 9PB13BMNJ52H ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
if not "%~1"=="" (
    echo [INFO] Loading Graphene payload: %1
    python3 graphene_9px.py "%~1"
) else (
    python3 graphene_9px.py
)
echo.
cmd.exe /k
