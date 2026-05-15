def parse_folder(name):

    name = name.strip()

    # kosong
    if not name:
        return None

    # harus diawali angka
    if not name[0].isdigit():
        return None

    parts = name.split(" ")

    # minimal harus ada tanggal + nama
    if len(parts) < 2:
        return None

    date_part = parts[0]

    # harus pakai dash
    if "-" not in date_part:
        return None

    ymd = date_part.split("-")

    # harus 3 bagian
    if len(ymd) != 3:
        return None

    year, month, day = ymd

    # semua harus angka
    if not (
        year.isdigit()
        and month.isdigit()
        and day.isdigit()
    ):
        return None

    # tahun harus 4 digit
    if len(year) != 4:
        return None

    month = int(month)
    day = int(day)

    # validasi bulan
    if month < 1 or month > 12:
        return None

    # validasi tanggal
    if day < 1 or day > 31:
        return None

    return {
        "year": year,
        "month": month,
        "day": day
    }