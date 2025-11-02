import os
import shutil
import sys
from pathlib import Path

def create_installer():
    """Create a complete installer for the File Organizer application"""
    
    print("=" * 60)
    print("File Organizer Made by Devesh - Installer Creator")
    print("=" * 60)
    print()
    
    # Define paths
    current_dir = Path.cwd()
    installer_dir = current_dir / "FileOrganizer_Installer"
    install_files_dir = installer_dir / "InstallFiles"
    
    print(f"Current directory: {current_dir}")
    print(f"Installer directory: {installer_dir}")
    print()
    
    # Create installer directory structure
    print("Creating installer directory structure...")
    if installer_dir.exists():
        shutil.rmtree(installer_dir)
    
    installer_dir.mkdir()
    install_files_dir.mkdir()
    
    # Copy application files
    print("Copying application files...")
    app_files = [
        ("dist/FileOrganizer_Final_New.exe", "FileOrganizer_Final_New.exe"),
        ("file_organizer.ico", "file_organizer.ico"),
        ("file.png", "file.png")
    ]
    
    for src, dst in app_files:
        src_path = current_dir / src
        if src_path.exists():
            shutil.copy2(src_path, install_files_dir / dst)
            print(f"  [OK] Copied {dst}")
        else:
            print(f"  [ERROR] Missing file: {src}")
    
    # Create installation script
    print("Creating installation script...")
    install_script = install_files_dir / "install_app.bat"
    create_install_script(install_script)
    
    # Create uninstall script
    print("Creating uninstall script...")
    uninstall_script = install_files_dir / "uninstall_app.bat"
    create_uninstall_script(uninstall_script)
    
    # Create readme file
    print("Creating README file...")
    readme_file = install_files_dir / "README.txt"
    create_readme(readme_file)
    
    # Create the main installer batch file
    print("Creating main installer...")
    main_installer = installer_dir / "FileOrganizer_Installer.bat"
    create_main_installer(main_installer, install_files_dir)
    
    print()
    print("=" * 60)
    print("Installer creation completed successfully!")
    print("=" * 60)
    print()
    print(f"Installer location: {main_installer}")
    print()
    print("To install the application:")
    print("1. Double-click FileOrganizer_Installer.bat")
    print("2. Follow the installation prompts")
    print("3. The application will be installed with desktop shortcut")
    print()

def create_install_script(script_path):
    """Create the installation script"""
    install_script_content = """@echo off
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
echo (Press Enter to use the default location: %ProgramFiles%\\FileOrganizerMadeByDevesh)
echo.
set /p "INSTALL_DIR=Installation Directory: "
if "!INSTALL_DIR!"=="" (
    set "INSTALL_DIR=%ProgramFiles%\\FileOrganizerMadeByDevesh"
)

REM Create installation directory
echo Creating installation directory: !INSTALL_DIR!
if not exist "!INSTALL_DIR!" mkdir "!INSTALL_DIR!"

REM Copy application files
echo Copying application files...
copy "FileOrganizer_Final_New.exe" "!INSTALL_DIR!\\" >nul
copy "file_organizer.ico" "!INSTALL_DIR!\\" >nul

REM Create desktop shortcut using PowerShell
echo Creating desktop shortcut...
powershell -Command ^
"$WshShell = New-Object -ComObject WScript.Shell; ^
$Shortcut = $WshShell.CreateShortcut([System.Environment]::GetFolderPath('Desktop') + '\\File Organizer Made by Devesh.lnk'); ^
$Shortcut.TargetPath = '!INSTALL_DIR!\\FileOrganizer_Final_New.exe'; ^
$Shortcut.IconLocation = '!INSTALL_DIR!\\file_organizer.ico'; ^
$Shortcut.WorkingDirectory = '!INSTALL_DIR!'; ^
$Shortcut.Description = 'File Organizer Application Made by Devesh'; ^
$Shortcut.Save()"

REM Create Start Menu shortcut
set "START_MENU=%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs"
echo Creating Start Menu shortcut...
powershell -Command ^
"$WshShell = New-Object -ComObject WScript.Shell; ^
$Shortcut = $WshShell.CreateShortcut('!START_MENU!\\File Organizer Made by Devesh.lnk'); ^
$Shortcut.TargetPath = '!INSTALL_DIR!\\FileOrganizer_Final_New.exe'; ^
$Shortcut.IconLocation = '!INSTALL_DIR!\\file_organizer.ico'; ^
$Shortcut.WorkingDirectory = '!INSTALL_DIR!'; ^
$Shortcut.Description = 'File Organizer Application Made by Devesh'; ^
$Shortcut.Save()"

REM Copy uninstall script to installation directory
copy "uninstall_app.bat" "!INSTALL_DIR!\\" >nul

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
"""
    
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(install_script_content)

def create_uninstall_script(script_path):
    """Create the uninstall script"""
    uninstall_script_content = """@echo off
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
set "INSTALL_DIR=%ProgramFiles%\\FileOrganizerMadeByDevesh"
if exist "!INSTALL_DIR!" (
    rmdir /s /q "!INSTALL_DIR!"
    echo  [OK] Removed application directory
) else (
    echo  [INFO] Application directory not found
)

REM Remove desktop shortcut
set "DESKTOP_SHORTCUT=%USERPROFILE%\\Desktop\\File Organizer Made by Devesh.lnk"
if exist "!DESKTOP_SHORTCUT!" (
    del "!DESKTOP_SHORTCUT!"
    echo  [OK] Removed desktop shortcut
) else (
    echo  [INFO] Desktop shortcut not found
)

REM Remove Start Menu shortcut
set "START_MENU_SHORTCUT=%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\File Organizer Made by Devesh.lnk"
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
"""
    
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(uninstall_script_content)

def create_readme(readme_path):
    """Create a README file for the installer"""
    readme_content = """File Organizer Made by Devesh
==============================

Thank you for installing File Organizer Made by Devesh!

This application helps you organize your files by:
- Viewing file lists with various sorting options
- Displaying video durations for video files
- Filtering files by type
- Saving file lists to text files

Installation
------------
The application has been installed to:
%ProgramFiles%\\FileOrganizerMadeByDevesh

A desktop shortcut and Start Menu shortcut have been created for easy access.

Features
--------
- Sort files by name, size, or video duration
- Filter files by type (videos, images, documents, etc.)
- View video durations without opening the files
- Clean, user-friendly interface
- No console windows appear during operation

Requirements
------------
- Windows 7 or later
- ffmpeg/ffprobe installed and accessible from PATH (for video duration feature)

Uninstallation
--------------
To uninstall the application:
1. Run the uninstall_app.bat file in the installation directory, or
2. Use the "Add or Remove Programs" feature in Windows Control Panel

Support
-------
For support, please contact the developer.

Enjoy organizing your files!
"""
    
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(readme_content)

def create_main_installer(installer_path, install_files_dir):
    """Create the main installer batch file"""
    main_installer_content = f"""@echo off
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
set "TEMP_DIR=%TEMP%\\FileOrganizerInstall"
if exist "!TEMP_DIR!" rmdir /s /q "!TEMP_DIR!"
mkdir "!TEMP_DIR!"

REM Copy installation files to temp directory
xcopy "{install_files_dir.name}\\*" "!TEMP_DIR!\\" /E /I /Y >nul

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
"""
    
    with open(installer_path, 'w', encoding='utf-8') as f:
        f.write(main_installer_content)

if __name__ == "__main__":
    create_installer()