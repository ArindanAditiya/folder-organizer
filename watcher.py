import os
import time
import string

from watchdog.observers import Observer

from event_handler import FolderHandler


def get_all_drives():

    drives = []

    for letter in string.ascii_uppercase:

        drive = f"{letter}:/"

        if os.path.exists(drive):

            drives.append(drive)

    return drives


def start_watching():

    event_handler = FolderHandler()

    observers = []

    drives = get_all_drives()

    print("💾 Drives ditemukan:\n")

    for drive in drives:

        print(f"✅ {drive}")

    print("\n🚀 Folder Organizer Active...\n")

    for drive in drives:

        observer = Observer()

        observer.schedule(
            event_handler,
            drive,
            recursive=True
        )

        observer.start()

        observers.append(observer)

        print(f"👀 Watching {drive}")

    try:

        while True:
            time.sleep(1)

    except KeyboardInterrupt:

        print("\n🛑 Stopping Organizer...\n")

        for observer in observers:

            observer.stop()

    for observer in observers:

        observer.join()