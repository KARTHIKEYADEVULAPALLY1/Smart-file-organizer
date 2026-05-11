import os
import shutil
# Read all files from current folder
files = os.listdir()
# Check every file
for file in files:
    # Move JPG files
    if file.endswith(".jpg"):
        os.makedirs("Images", exist_ok=True)
        shutil.move(file, f"Images/{file}")
    # Move PDF files
    elif file.endswith(".pdf"):
        os.makedirs("PDFs", exist_ok=True)
        shutil.move(file, f"PDFs/{file}")
    # Move MP4 files
    elif file.endswith(".mp4"):
        os.makedirs("Videos", exist_ok=True)
        shutil.move(file, f"Videos/{file}")
print("Files Organized Successfully")