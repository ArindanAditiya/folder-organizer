from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from validator import parse_folder
from organizer import organize_folder
from config import SOURCE_PATH

import time
import os


class FolderHandler(FileSystemEventHandler):

    def on_moved(self, event):

        # hanya folder
        if not event.is_directory:
            return

        # path lengkap folder setelah rename
        folder_path = event.dest_path

        # ambil nama folder saja
        folder_name = os.path.basename(folder_path)

        # validasi nama folder
        result = parse_folder(folder_name)

        if result:

            print(f"[VALID] {folder_name}")

            organize_folder(
                folder_path,
                folder_name,
                result
            )

        else:
            print(f"[SKIP] {folder_name}")


def start_watching():

    event_handler = FolderHandler()

    observer = Observer()

    observer.schedule(
        event_handler,
        SOURCE_PATH,
        recursive=True
    )

    observer.start()

    print("👀 Watching rename events...")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()

    observer.join()