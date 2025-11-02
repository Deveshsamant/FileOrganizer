@echo off
setlocal enabledelayedexpansion

echo =====================================================
echo File Organizer Made by Devesh - Installation
echo =====================================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% NEQ 0 (
    echo This installer requires administrator privileges.
    echo Please right-click and select "Run as administrator".
    echo.
    pause
    exit /b 1
)

REM Ask user for installation directory
echo Please specify the installation directory:
echo (Press Enter to use the default location: %ProgramFiles%\FileOrganizerMadeByDevesh)
echo.
set /p "INSTALL_DIR=Installation Directory: "
if "!INSTALL_DIR!"=="" (
    set "INSTALL_DIR=%ProgramFiles%\FileOrganizerMadeByDevesh"
)

REM Create installation directory
echo Creating installation directory: !INSTALL_DIR!
if not exist "!INSTALL_DIR!" mkdir "!INSTALL_DIR!"

REM Copy application files
echo Copying application files...
copy "FileOrganizer_Final_New.exe" "!INSTALL_DIR!\" >nul
copy "file_organizer.ico" "!INSTALL_DIR!\" >nul

REM Create desktop shortcut using PowerShell
echo Creating desktop shortcut...
powershell -Command ^
"$WshShell = New-Object -ComObject WScript.Shell; ^
$Shortcut = $WshShell.CreateShortcut([System.Environment]::GetFolderPath('Desktop') + '\File Organizer Made by Devesh.lnk'); ^
$Shortcut.TargetPath = '!INSTALL_DIR!\FileOrganizer_Final_New.exe'; ^
$Shortcut.IconLocation = '!INSTALL_DIR!\file_organizer.ico'; ^
$Shortcut.WorkingDirectory = '!INSTALL_DIR!'; ^
$Shortcut.Description = 'File Organizer Application Made by Devesh'; ^
$Shortcut.Save()"

REM Create Start Menu shortcut
set "START_MENU=%APPDATA%\Microsoft\Windows\Start Menu\Programs"
echo Creating Start Menu shortcut...
powershell -Command ^
"$WshShell = New-Object -ComObject WScript.Shell; ^
$Shortcut = $WshShell.CreateShortcut('!START_MENU!\File Organizer Made by Devesh.lnk'); ^
$Shortcut.TargetPath = '!INSTALL_DIR!\FileOrganizer_Final_New.exe'; ^
$Shortcut.IconLocation = '!INSTALL_DIR!\file_organizer.ico'; ^
$Shortcut.WorkingDirectory = '!INSTALL_DIR!'; ^
$Shortcut.Description = 'File Organizer Application Made by Devesh'; ^
$Shortcut.Save()"

REM Copy uninstall script to installation directory
copy "uninstall_app.bat" "!INSTALL_DIR!\" >nul

echo.
echo =====================================================
echo Installation completed successfully!
echo =====================================================
echo.
echo The File Organizer application has been installed to:
echo !INSTALL_DIR!
echo.
echo A desktop shortcut has been created.
echo A Start Menu shortcut has been created.
echo.
echo Press any key to continue...
pause >nul
