# File Organizer Made by Devesh - Installation Guide

This guide explains how to install the File Organizer application on Windows systems.

## Installation Package Contents

The installation package includes:
- `FileOrganizer_Installer.bat` - Main installer script
- `InstallFiles/` - Directory containing all application files:
  - `FileOrganizer_Final_New.exe` - Main application executable
  - `file_organizer.ico` - Application icon
  - `install_app.bat` - Installation script
  - `uninstall_app.bat` - Uninstallation script
  - `README.txt` - Application information

## Installation Instructions

### Method 1: Using the Installer (Recommended)

1. **Download and Extract**
   - Download the `FileOrganizer_Installer.zip` file
   - Extract it to a folder on your computer

2. **Run the Installer**
   - Navigate to the extracted folder
   - Right-click on `FileOrganizer_Installer.bat`
   - Select "Run as administrator" (required for installation)

3. **Follow Installation Prompts**
   - Click "Yes" when prompted by User Account Control
   - Read the installation information
   - Press "Y" and Enter to proceed with installation
   - The installer will:
     - Copy application files to `C:\Program Files\FileOrganizerMadeByDevesh\`
     - Create a desktop shortcut
     - Create a Start Menu shortcut

4. **Complete Installation**
   - Press any key when installation is complete
   - The application will launch automatically

### Method 2: Manual Installation

If you prefer to install manually:

1. Create a folder at `C:\Program Files\FileOrganizerMadeByDevesh\`
2. Copy these files to the folder:
   - `FileOrganizer_Final_New.exe`
   - `file_organizer.ico`
   - `uninstall_app.bat`
3. Create a desktop shortcut manually:
   - Right-click on desktop
   - Select "New" → "Shortcut"
   - Set target to `C:\Program Files\FileOrganizerMadeByDevesh\FileOrganizer_Final_New.exe`
   - Set icon to `C:\Program Files\FileOrganizerMadeByDevesh\file_organizer.ico`

## Features After Installation

Once installed, the File Organizer application provides:

- **File Organization**: View and sort files in any folder
- **Video Duration Display**: See video durations without opening files
- **Multiple Sorting Options**: Sort by name, size, or duration
- **File Filtering**: Filter by file type (videos, images, documents, etc.)
- **Export Functionality**: Save file lists to text files
- **No Console Windows**: Clean interface without command prompt popups

## System Requirements

- Windows 7 or later
- ffmpeg/ffprobe installed and accessible from PATH (for video duration feature)

## Uninstallation

To remove the application from your system:

### Method 1: Using the Uninstaller
1. Navigate to `C:\Program Files\FileOrganizerMadeByDevesh\`
2. Run `uninstall_app.bat` as administrator
3. Confirm uninstallation when prompted

### Method 2: Manual Removal
1. Delete the folder `C:\Program Files\FileOrganizerMadeByDevesh\`
2. Delete the desktop shortcut
3. Delete the Start Menu shortcut at:
   `C:\Users\[Username]\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\File Organizer Made by Devesh.lnk`

## Troubleshooting

### Installation Issues
- **"Access Denied"**: Make sure to run the installer as administrator
- **Files not copying**: Check antivirus software isn't blocking the installation

### Application Issues
- **Video durations show as "N/A"**: Ensure ffmpeg/ffprobe is installed and in your system PATH
- **Application won't start**: Check that all required files are in the installation directory

### Shortcut Issues
- **Desktop shortcut missing**: Run the installer again or create manually
- **Start Menu shortcut missing**: Run the installer again or create manually

## Support

For support with the File Organizer application, please contact the developer.

Enjoy organizing your files with File Organizer Made by Devesh!