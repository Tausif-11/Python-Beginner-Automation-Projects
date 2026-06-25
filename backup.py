import datetime
import os
import shutil
import time
import schedule

# TODO: Replace these placeholders with your actual directory paths
SOURCE_DIR = "path/to/your/source/folder"
DESTINATION_DIR = "path/to/your/backup/destination"

def copy_folder_to_directory(source, dest):
    today = datetime.date.today()
    dest_dir = os.path.join(dest, str(today))
    
    try:
        shutil.copytree(source, dest_dir)
        print(f"Folder successfully backed up to: {dest_dir}")
    except FileExistsError:
        print(f"Backup skipped: A backup folder already exists for today in {dest}")
    except Exception as e:
        print(f"An error occurred during backup: {e}")

# Schedules the backup task to run daily at 6:57 PM (18:57)
schedule.every().day.at("18:57").do(lambda: copy_folder_to_directory(SOURCE_DIR, DESTINATION_DIR))

print(f"Backup scheduler started. Monitoring source: {SOURCE_DIR}")
while True:
    schedule.run_pending()
    time.sleep(60)  # Check the schedule every minute