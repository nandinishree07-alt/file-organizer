import os
import shutil

# Change this to your folder path
folder_path = "test_folder"

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"]
}

def create_folders(path):
    for category in file_types:
        folder = os.path.join(path, category)
        if not os.path.exists(folder):
            os.mkdir(folder)

def move_files(path):
    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        # Skip folders
        if os.path.isfile(file_path):
            _, ext = os.path.splitext(file)

            for category, extensions in file_types.items():
                if ext.lower() in extensions:
                    destination = os.path.join(path, category)
                    shutil.move(file_path, destination)

def organize_files(path):
    create_folders(path)
    move_files(path)
    print("✅ Files organized successfully!")

# Run the program
organize_files(folder_path)