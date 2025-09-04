import os
import shutil
from pathlib import Path

# File type mapping
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".tar", ".gz", ".rar"],
}

def get_unique_filename(target_dir: Path, filename: str) -> Path:
    """
    If filename already exists in target_dir, add a suffix (_1, _2, ...).
    """
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    new_path = target_dir / new_filename

    while new_path.exists():
        new_filename = f"{base}_{counter}{ext}"
        new_path = target_dir / new_filename
        counter += 1

    return new_path

def organize_folder(folder_path):
    folder = Path(folder_path)

    for file in folder.iterdir():
        if file.is_file():
            moved = False
            for category, extensions in FILE_TYPES.items():
                if file.suffix.lower() in extensions:
                    target_dir = folder / category
                    target_dir.mkdir(exist_ok=True)
                    unique_path = get_unique_filename(target_dir, file.name)
                    shutil.move(str(file), str(unique_path))
                    moved = True
                    break
            if not moved:
                other_dir = folder / "Others"
                other_dir.mkdir(exist_ok=True)
                unique_path = get_unique_filename(other_dir, file.name)
                shutil.move(str(file), str(unique_path))

if __name__ == "__main__":
    downloads = str(Path.home() / "Downloads")
    organize_folder(downloads)
    print("Files organized with duplicate handling!")
