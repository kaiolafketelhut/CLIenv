@echo off
TITLE p1ng — Boot Box Runner v1.1.0.0 [Store ID: 9N345CMT5TG1]
echo ================================================================
echo          p1ng 64-BIT BOOT BOX RUNNER (v1.1.0.0)
echo Store ID: 9N345CMT5TG1 ^| Publisher: Kai Olaf Ketelhut
echo ================================================================
echo.
echo [1] Launch 64-bit p1ng Environment (x64 Native)
echo [2] Launch 32-bit p1ng Environment (x86 Compatibility Box)
echo [3] Exit Boot Box
echo.
CHOICE /C 123 /M "Select environment to boot:"
if errorlevel 3 exit /b
if errorlevel 2 goto run_x86
if errorlevel 1 goto run_x64

:run_x64
echo.
echo Starting 64-bit p1ng v1.1.0.0 Boot Box...
call p1ng_layout_x64\p1ng.bat
goto end

:run_x86
echo.
echo Starting 32-bit p1ng v1.1.0.0 Compatibility Box...
call p1ng_layout_x86\p1ng.bat
goto end

:end
