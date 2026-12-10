@echo off
cd /d %~dp0
TITLE Chess FAT77 - DIY Chess Programming Kit (x86) [Store ID: 9PK4XRGJ4VLS]
echo ======================================================================
echo Chess FAT77 DIY Chess Programming Kit & X: Drive Manager [X86]
echo Store ID: 9PK4XRGJ4VLS ^| Publisher: Kai Olaf Ketelhut
echo ======================================================================
echo [UI PROMPT] Define by 0x2350: Local Host UI Starting Point Initialized
echo Workspace: %CD%
echo Mounting Arduino FAT77 filesystem to X: drive for chess engine firmware...
if exist X:\ (
    echo [INFO] X: drive is active and accessible.
) else (
    echo [INFO] Mapping X: drive container for Chess FAT77 storage...
    subst X: .
)
echo.
python3 chess_engine.py
echo.
if not "%~1"=="" (
    echo [INFO] Loading chess game / FEN / PGN payload: %1
)
echo.
cmd.exe /k
