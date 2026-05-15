import os
import shutil

from config import ARCHIVE_PATH


MONTH_NAMES = {
    1: "JANUARI",
    2: "FEBRUARI",
    3: "MARET",
    4: "APRIL",
    5: "MEI",
    6: "JUNI",
    7: "JULI",
    8: "AGUSTUS",
    9: "SEPTEMBER",
    10: "OKTOBER",
    11: "NOVEMBER",
    12: "DESEMBER"
}


def organize_folder(folder_path, folder_name, data):

    year = data["year"]
    month = data["month"]

    month_folder = f"{month}. {MONTH_NAMES[month]}"

    # target:
    # D:/@2026/4. APRIL/
    target_path = os.path.join(
        ARCHIVE_PATH,
        f"@{year}",
        month_folder
    )

    # buat folder otomatis kalau belum ada
    os.makedirs(target_path, exist_ok=True)

    # folder tujuan akhir
    destination_folder = os.path.join(
        target_path,
        folder_name
    )

    # skip kalau folder tujuan sudah ada
    if os.path.exists(destination_folder):

        print(f"[EXIST] {folder_name}")

        return

    try:

        # pindahkan folder
        shutil.move(folder_path, destination_folder)

        print(f"[MOVED] {folder_name}")

    except Exception as e:

        print(f"[ERROR] {folder_name} -> {e}")