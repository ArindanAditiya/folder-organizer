import os


def scan_folders(path, max_depth=10):

    folders = []

    def scan(current_path, current_depth):

        # stop kalau melebihi batas depth
        if current_depth > max_depth:
            return

        try:

            for item in os.listdir(current_path):

                full_path = os.path.join(current_path, item)

                # hanya folder
                if os.path.isdir(full_path):

                    folders.append(full_path)

                    # scan subfolder lagi
                    scan(full_path, current_depth + 1)

        except PermissionError:
            # skip folder yang tidak punya akses
            pass

        except FileNotFoundError:
            # kalau folder tiba-tiba hilang
            pass

    scan(path, 0)

    return folders