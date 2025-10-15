import os
from pathlib import Path

files = os.listdir(".")
for file in files:
    print(file)

#using scandir
# path = "/home/nziza/Documents"
# with os.scandir(path) as entries:
#     for file in entries:
#         if file.is_file():
#             print(file.name)
            
#using pathLib<
path = Path("/home/nziza/Documents/code")
files = path.iterdir()
for file in files:
    if file.is_file():
        print(file.name)
#using generator expressions
base_path = Path("/home/nziza/Downloads")
files_in_path = (file for entry in base_path.iterdir() if file.is_file())
for file in files_in_path:
    print(file.name)