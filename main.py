import os
import hashlib

directory = "./example_folder"

def scan_directory(path):
    path_list = []
    abs_path = path
    for filename in os.listdir(abs_path):
        file_path = os.path.join(abs_path, filename)
        if os.path.isfile(file_path):
            path_list.append(file_path)
    return path_list

hash_dict = {}
hash_list = []
for file in scan_directory(directory):
    h = hashlib.md5()
    with open(file, "rb") as f:
        while data := f.read(8192):
            h.update(data)
        hash_list.append(h.hexdigest())
        


for el in hash_list:
    if(hash_list.count(el) > 1):
        file_list = []
        hash_dict[el] = file_list
        path_list = scan_directory(directory)
        for i, val in enumerate(hash_list):
            if val == el:
                file_list.append(path_list[i])

print(hash_dict)