@echo off
TITLE Task Tooley Task Manager (x64) [Store ID: 9MX15H6V2NLH]
echo ======================================================================
echo Task Tooley - Task Manager App with Autoexec [X64]
echo Store ID: 9MX15H6V2NLH ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
python3 task_manager_engine.py
echo.
cmd.exe /k
