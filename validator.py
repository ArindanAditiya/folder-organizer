import re


def is_valid_folder_name(folder_name):

    pattern = r"^\d{4}-\d{2}-\d{2}\s.+"

    return re.match(pattern, folder_name)