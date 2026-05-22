import os
import time

from config import MONTH_NAMES


def organize_folder(folder_path):

    folder_name = os.path.basename(folder_path)

    try:

        year, month, _ = folder_name.split(" ")[0].split("-")

    except ValueError:

        return

    month_folder = MONTH_NAMES.get(month)

    if not month_folder:

        return

    drive = os.path.splitdrive(folder_path)[0] + "/"

    target_path = os.path.join(
        drive,
        f"@{year}",
        month_folder
    )

    os.makedirs(target_path, exist_ok=True)

    destination = os.path.join(
        target_path,
        folder_name
    )

    # kalau sudah ada skip
    if os.path.exists(destination):

        print(f"\n⚠️ Folder sudah ada:")
        print(destination)

        return

    # retry rename
    for attempt in range(5):

        try:

            os.rename(folder_path, destination)

            print(f"\n⚡ Instant Move")
            print(f"📂 {folder_name}")
            print(f"➡️ {destination}\n")

            return

        except PermissionError:

            time.sleep(0.2)

    print(f"\n❌ Gagal memindahkan:")
    print(folder_name)