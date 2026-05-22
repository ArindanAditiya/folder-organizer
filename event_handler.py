import os
import time

from watchdog.events import FileSystemEventHandler

from validator import is_valid_folder_name
from organizer import organize_folder


class FolderHandler(FileSystemEventHandler):

    def on_created(self, event):

        if event.is_directory:

            self.process(event.src_path)

    def on_moved(self, event):

        if event.is_directory:

            self.process(event.dest_path)

    def process(self, folder_path):

        folder_name = os.path.basename(folder_path)

        # skip folder archive
        if folder_name.startswith("@"):
            return

        # skip recycle bin
        if "$RECYCLE.BIN" in folder_path:
            return

        # skip system folder
        if "System Volume Information" in folder_path:
            return

        # delay kecil biar explorer windows aman
        time.sleep(0.2)

        # validasi format folder
        if is_valid_folder_name(folder_name):

            organize_folder(folder_path)