import os
import shutil
import logging
from pathlib import Path
from datetime import datetime

# =========================================================
# FILE ORGANIZER SCRIPT
# =========================================================

# ----------- CONFIGURATION -----------------

# Change this path to your target directory
SOURCE_DIRECTORY = r"YOUR_FOLDER_PATH"

# Folder categories based on file extensions
FILE_CATEGORIES = {
    "Documents": [".txt", ".pdf", ".docx", ".doc", ".xlsx", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Code": [".py", ".java", ".c", ".cpp", ".html", ".css", ".js"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Archives": [".zip", ".rar", ".7z"],
}

# ---------------------------------------------------------

# Create log file
log_filename = f"file_organizer_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

logging.basicConfig(
    filename=log_filename,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------------------------------------------------

def get_category(file_extension):
    """
    Return category name based on file extension.
    """
    for category, extensions in FILE_CATEGORIES.items():
        if file_extension.lower() in extensions:
            return category
    return "Others"


def create_folder_if_not_exists(folder_path):
    """
    Create folder if it does not exist.
    """
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        logging.info(f"Created folder: {folder_path}")


def generate_unique_filename(destination_folder, filename):
    """
    Handle duplicate filenames.
    Example:
    file.txt -> file_1.txt
    """
    file_path = Path(destination_folder) / filename

    if not file_path.exists():
        return filename

    stem = file_path.stem
    suffix = file_path.suffix

    counter = 1

    while True:
        new_filename = f"{stem}_{counter}{suffix}"
        new_file_path = Path(destination_folder) / new_filename

        if not new_file_path.exists():
            return new_filename

        counter += 1


def organize_files(source_directory):
    """
    Organize files into categorized folders.
    """
    if not os.path.exists(source_directory):
        print("Directory does not exist.")
        logging.error("Source directory does not exist.")
        return

    logging.info(f"Started organizing: {source_directory}")

    for item in os.listdir(source_directory):

        item_path = os.path.join(source_directory, item)

        # Skip folders
        if os.path.isdir(item_path):
            continue

        try:
            file_extension = Path(item).suffix

            category = get_category(file_extension)

            destination_folder = os.path.join(source_directory, category)

            create_folder_if_not_exists(destination_folder)

            unique_filename = generate_unique_filename(
                destination_folder,
                item
            )

            destination_path = os.path.join(
                destination_folder,
                unique_filename
            )

            shutil.move(item_path, destination_path)

            print(f"Moved: {item} --> {category}/")

            logging.info(
                f"Moved file '{item}' to '{destination_folder}'"
            )

        except PermissionError:
            print(f"Permission denied: {item}")

            logging.error(
                f"Permission denied while processing '{item}'"
            )

        except Exception as e:
            print(f"Error processing {item}: {e}")

            logging.error(
                f"Error processing '{item}': {e}"
            )

    logging.info("File organization completed.")
    print("\nOrganization Completed Successfully!")
    print(f"Log file created: {log_filename}")


# ---------------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------------

if __name__ == "__main__":
    organize_files(SOURCE_DIRECTORY)