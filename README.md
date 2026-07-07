# File Organizer

A Python utility that automatically organizes files in your Downloads folder by file type into categorized subdirectories.

## Overview

This script scans your Downloads folder and sorts files into organized subdirectories based on their file extensions. It creates folders automatically and handles file movements with error handling.

## Features

- **Automatic Organization** - Sorts files by type into dedicated folders
- **Safe File Operations** - Handles file movement errors gracefully
- **Auto-Create Folders** - Creates required folders if they don't exist
- **Status Updates** - Provides feedback on folder creation and file movements
- **Multiple File Types** - Supports 9 common file types

## Supported File Types

| Extension | Folder Name |
|-----------|-------------|
| `.txt` | Text files |
| `.pdf` | Pdf files |
| `.png` | Png files |
| `.jpg` | Jpg files |
| `.jpeg` | Jpeg files |
| `.exe` | Exe files |
| `.csv` | Csv files |
| `.xlsx` | Xlx files |
| `.docx` | Docx files |

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Installation

1. Clone or download the project
2. Ensure Python is installed on your system

## Usage

Run the script from the command line:

```bash
python file_organizer.py
```

### Example Output

```
Text files folder ready
Pdf files folder ready
Png files folder ready
...
document.txt is moved to Text files
presentation.pdf is moved to Pdf files
screenshot.png is moved to Png files
```

## How It Works

1. **Folder Initialization** - Creates all required file type folders in Downloads if they don't exist
2. **File Scanning** - Iterates through all files in the Downloads directory
3. **File Classification** - Checks file extension against the supported types list
4. **File Organization** - Moves matching files to their designated folders
5. **Error Handling** - Catches and reports any issues during file movement

## Error Handling

The script includes try-catch error handling for file operations. Common errors that may occur:

- **Permission Denied** - File is locked or protected
- **File Not Found** - File was deleted before moving
- **Disk Full** - Not enough space to move files
- **Invalid Path** - Path issues (handled by pathlib)

All errors are reported to the console without stopping the script.

## Customization

To add more file types, edit the `FOLDERS` dictionary:

```python
FOLDERS = {
    ".txt": DOWNLOADS / "Text files",
    ".pdf": DOWNLOADS / "Pdf files",
    # Add more file types here:
    ".mp3": DOWNLOADS / "Music files",
    ".mp4": DOWNLOADS / "Video files",
}
```

## Notes

- The script only moves files, not folders
- Hidden files and system files are treated like regular files
- File names are preserved during movement
- Running the script multiple times is safe - it won't duplicate operations
