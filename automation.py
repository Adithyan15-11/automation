import os
import shutil

# --- CONFIGURATION ---
# REPLACE THIS with the path to the folder you want to clean.
# Windows Example: r"C:\Users\YourName\Downloads\TestFolder"
# Mac/Linux Example: "/Users/YourName/Downloads/TestFolder"
source_dir = r"C:\Users\ADITHYAN S\Downloads"

# Define where files should go based on extension
extensions = {
    ".jpg": "Images",
    ".png": "Images",
    ".jpeg": "Images",
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".exe": "Installers",
    ".zip": "Archives"
}


def clean_folder():
    # 1. Check if the source directory actually exists
    if not os.path.exists(source_dir):
        print(f"Error: The folder '{source_dir}' does not exist.")
        return

    print(f"Cleaning: {source_dir}...")

    # 2. Loop through all files in the folder
    for filename in os.listdir(source_dir):
        # Create full path to the file
        file_path = os.path.join(source_dir, filename)

        # Skip if it's a folder, we only want to move files
        if os.path.isdir(file_path):
            continue

        # Get the file extension (convert to lowercase to handle .JPG and .jpg)
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # 3. Check if we have a rule for this extension
        if ext in extensions:
            folder_name = extensions[ext]

            # Create the destination path
            target_folder = os.path.join(source_dir, folder_name)

            # Create the sub-folder if it doesn't exist yet
            if not os.path.exists(target_folder):
                os.makedirs(target_folder)

            # Move the file
            new_path = os.path.join(target_folder, filename)
            shutil.move(file_path, new_path)
            print(f"Moved: {filename} -> {folder_name}/")
        else:
            print(f"Skipped: {filename} (Unknown type)")


if __name__ == "__main__":
    clean_folder()