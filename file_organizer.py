import os
import shutil
from pathlib import Path

# Categories and their file extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Music": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".wmv"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
}

def organize_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        print(f"❌ Folder {folder_path} does not exist!")
        return

    for file in folder.iterdir():
        if file.is_file():
            moved = False
            for category, extensions in FILE_CATEGORIES.items():
                if file.suffix.lower() in extensions:
                    target_folder = folder / category
                    target_folder.mkdir(exist_ok=True)
                    shutil.move(str(file), target_folder / file.name)
                    print(f"📂 Moved {file.name} → {category}")
                    moved = True
                    break

            if not moved:  # If file type not in categories
                other_folder = folder / "Others"
                other_folder.mkdir(exist_ok=True)
                shutil.move(str(file), other_folder / file.name)
                print(f"📂 Moved {file.name} → Others")

    print("\n✅ Organizing complete!")

if __name__ == "__main__":
    print("=== File Organizer Tool ===")
    folder = input("Enter the path of the folder you want to organize: ").strip()

    if folder == "":
        folder = str(Path.home() / "Downloads")  # default = Downloads folder

    organize_folder(folder)
