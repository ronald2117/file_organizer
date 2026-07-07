from pathlib import Path
import shutil

DOWNLOADS = Path.home() / "Downloads"
FOLDERS = {
    ".txt": DOWNLOADS / "Text files",
    ".pdf": DOWNLOADS / "Pdf files",
    ".png": DOWNLOADS / "Png files",
    ".jpg": DOWNLOADS / "Jpg files",
    ".jpeg": DOWNLOADS / "Jpeg files",
    ".exe": DOWNLOADS / "Exe files",
    ".csv": DOWNLOADS / "Csv files",
    ".xlsx": DOWNLOADS / "Xlx files",
    ".docx": DOWNLOADS / "Docx files"
}

for folder in FOLDERS.values():
    folder.mkdir(parents=True, exist_ok=True)
    print(f"{folder.name} folder ready")


for file in DOWNLOADS.iterdir():
    if not file.is_file():
        continue

    suffix = file.suffix.lower()
    if suffix in FOLDERS:
        try:
            shutil.move(str(file), str(FOLDERS[suffix] / file.name))
            print(f"{file.name} is moved to {FOLDERS[suffix].name}")
        except Exception as e:
            print(f"Error moving {file.name}: {e}")
