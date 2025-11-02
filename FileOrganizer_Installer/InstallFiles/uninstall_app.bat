@echo off
setlocal enabledelayedexpansion

echo =====================================================
echo File Organizer Made by Devesh - Uninstallation
echo =====================================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% NEQ 0 (
    echo This uninstaller requires administrator privileges.
    echo Please right-click and select "Run as administrator".
    echo.
    pause
    exit /b 1
)

REM Confirmation
echo This will completely remove File Organizer Made by Devesh from your system.
set /p "confirm=Are you sure you want to continue? (Y/N): "
if /i not "%confirm%"=="Y" (
    echo Uninstallation cancelled.
    echo.
    pause
    exit /b 0
)

echo.
echo Removing application files...

REM Remove installation directory
set "INSTALL_DIR=%ProgramFiles%\FileOrganizerMadeByDevesh"
if exist "!INSTALL_DIR!" (
    rmdir /s /q "!INSTALL_DIR!"
    echo  [OK] Removed application directory
) else (
    echo  [INFO] Application directory not found
)

REM Remove desktop shortcut
set "DESKTOP_SHORTCUT=%USERPROFILE%\Desktop\File Organizer Made by Devesh.lnk"
if exist "!DESKTOP_SHORTCUT!" (
    del "!DESKTOP_SHORTCUT!"
    echo  [OK] Removed desktop shortcut
) else (
    echo  [INFO] Desktop shortcut not found
)

REM Remove Start Menu shortcut
set "START_MENU_SHORTCUT=%APPDATA%\Microsoft\Windows\Start Menu\Programs\File Organizer Made by Devesh.lnk"
if exist "!START_MENU_SHORTCUT!" (
    del "!START_MENU_SHORTCUT!"
    echo  [OK] Removed Start Menu shortcut
) else (
    echo  [INFO] Start Menu shortcut not found
)

echo.
echo =====================================================
echo Uninstallation completed successfully!
echo =====================================================
echo.
echo File Organizer Made by Devesh has been removed from your system.
echo.
pause
