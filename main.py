import os
import hashlib



def scan_directory(path):
    path_list = []
    abs_path = os.path.abspath(path)
    for filename in os.listdir(abs_path):
        file_path = os.path.join(abs_path, filename)
        if os.path.isfile(file_path):
            path_list.append(file_path)
    return path_list


