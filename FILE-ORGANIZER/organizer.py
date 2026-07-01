import os
import shutil

# Folder to organize
folder = "TestFolder"

# Check whether the folder exists
if not os.path.exists(folder):
    print("TestFolder does not exist!")
    exit()

# Read all files
files = os.listdir(folder)

# Dictionary of file extensions
file_types = {
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",

    ".pdf": "PDFs",

    ".txt": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",

    ".py": "Python Files"
}

# Loop through every file
for file in files:

    source = os.path.join(folder, file)

    # Skip folders
    if os.path.isdir(source):
        continue

    # Split filename and extension
    filename, extension = os.path.splitext(file)

    # Convert extension to lowercase
    extension = extension.lower()

    if extension in file_types:

        destination_folder = os.path.join(folder, file_types[extension])

        # Create destination folder
        os.makedirs(destination_folder, exist_ok=True)

        destination = os.path.join(destination_folder, file)

        shutil.move(source, destination)

        print(f"{file}  --->  {file_types[extension]}")

    else:
        print(f"{file} : Unknown File Type")

print("\nAll files organized successfully!")