@echo off
TITLE FAT77 Arduino X: Drive Manager (x64) [Store ID: 9MW887RPKCVW]
echo ======================================================================
echo FAT77 Arduino X: Drive Manager Runtime [X64]
echo Store ID: 9MW887RPKCVW ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo Workspace: %CD%
echo Mounting Arduino FAT77 filesystem to X: drive...
if exist X:\ (
    echo [INFO] X: drive is active and accessible.
) else (
    echo [INFO] Mapping X: drive container for Arduino FAT77 storage...
    subst X: .
)
echo.
cmd.exe /k
