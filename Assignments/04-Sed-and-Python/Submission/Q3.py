from pathlib import Path

directory = Path.home()

dirs = []
for dir in directory.rglob("*"):
    if dir.is_dir():
        size = 0
        
        try:
            for file in dir.rglob("*"):
                if file.is_file():
                    size += file.stat().st_size
            dirs.append([dir,size])
        except PermissionError:
            continue
        
dirs.sort(key=lambda x: x[1],reverse=True)

count = 0
for dir in dirs:
    print(dir[0]," : ",dir[1]," Bytes")
    count+=1
    if(count == 10):
        break