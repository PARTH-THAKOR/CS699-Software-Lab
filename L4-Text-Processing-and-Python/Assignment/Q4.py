import sys
from pathlib import Path

directory = Path(sys.argv[1])

duplicate_files = dict()
for file in directory.rglob("*"):
    if file.is_file():
        if file.name in duplicate_files:
            duplicate_files[file.name]+=1
        else:
            duplicate_files[file.name]=0
                    
for name,freq in duplicate_files.items():
    if freq > 0:
        print(name)