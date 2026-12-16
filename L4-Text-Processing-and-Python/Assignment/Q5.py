import sys
from pathlib import Path

directories = []
for arg in sys.argv[1:]:
    directories.append(Path(arg))

for directory in directories:
    if directory.is_dir():
        print(directory," Exists")
            
        count = 0
        for file in directory.rglob("*"):
            if file.is_file():
                count += 1
        print("total number of files in ",directory,":", count)
            
        size = 0
        for file in directory.rglob("*"):
            if file.is_dir():
                size += file.stat().st_size
        print("total disk usage of ",directory,":", size, "bytes")
            
        if size < 100000000:
            print(directory," is small")
        elif size >= 100000000 and size <= 1000000000:
            print(directory," is medium")
        else:
            print(directory," is large")
        
        print()
    else:
        print(directory," Not Exists")
        print()
        