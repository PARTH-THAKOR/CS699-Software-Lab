import sys
from pathlib import Path

directory = Path(sys.argv[1])

if directory.is_dir():
    print(f"{directory} exists")

    count = 0
    for file in directory.rglob("*"):
        if file.is_file():
            count += 1
    print("total number of files:", count)
    
    size = 0
    for file in directory.rglob("*"):
        if file.is_dir():
            size += file.stat().st_size
    print("total disk usage: ", size, "bytes")
    
    files = []
    for file in directory.rglob("*"):
        if file.is_file():
            files.append(file)
    files.sort(key=lambda x: x.stat().st_mtime)
    
    print("all files sorted by modification time")
    for file in files:
        print(file)

else:
    print(f"${directory} not exists")

print("Analysis Completed")