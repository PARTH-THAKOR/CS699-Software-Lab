import sys
import subprocess

process_name = sys.argv[1]

with open("pr.txt", "w") as f:

    f.write("Process Report")
    result = subprocess.run(["ps"], capture_output=True, text=True)
    found = False

    for line in result.stdout.splitlines():
        data = line.split()
        if data[3] == process_name:
            found = True
            pid = data[0]
            break

    if found:
        f.write("\nProcess " + process_name + " is running")
        f.write("\nPID of " + process_name + " is: ")
        f.write(pid)
        result = subprocess.run(
            ["ps", "-o", "comm,%cpu"],
            capture_output=True,
            text=True
        )
        for line in result.stdout.splitlines():
            data = line.split()
            if data[0] == process_name:
                f.write("\nCPU Usage of " + process_name + " is: ")
                f.write(data[1])
                break
        result = subprocess.run(
            ["ps", "-o", "comm,%mem"],
            capture_output=True,
            text=True
        )

        for line in result.stdout.splitlines():
            data = line.split()
            if data[0] == process_name:
                f.write("\nMemory Usage of " + process_name + " is: ")
                f.write(data[1])
                break
    else:
        f.write("\nProcess " + process_name + " is not running")