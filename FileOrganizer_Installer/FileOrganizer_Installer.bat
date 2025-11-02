@echo off
title File Organizer Made by Devesh - Installer
setlocal

echo =====================================================
echo File Organizer Made by Devesh - Installer
echo =====================================================
echo.
echo This installer will set up the File Organizer application
echo on your computer and create desktop shortcuts.
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% NEQ 0 (
    echo This installer requires administrator privileges.
    echo.
    echo Please right-click on this file and select:
    echo "Run as administrator"
    echo.
    pause
    exit /b 1
)

echo Ready to install File Organizer Made by Devesh.
echo.
set /p "proceed=Do you want to proceed with installation? (Y/N): "
if /i not "%proceed%"=="Y" (
    echo Installation cancelled.
    echo.
    pause
    exit /b 0
)

echo.
echo Starting installation...
echo.

REM Extract files to temporary directory
set "TEMP_DIR=%TEMP%\FileOrganizerInstall"
if exist "!TEMP_DIR!" rmdir /s /q "!TEMP_DIR!"
mkdir "!TEMP_DIR!"

REM Copy installation files to temp directory
xcopy "InstallFiles\*" "!TEMP_DIR!\" /E /I /Y >nul

REM Change to temp directory and run installation script
pushd "!TEMP_DIR!"
call install_app.bat
popd

REM Clean up
rmdir /s /q "!TEMP_DIR!"

echo.
echo Installer finished.
echo.
pause
