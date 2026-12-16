import subprocess

with open("sir.txt", "w") as f:
    f.write("System Information Report")

    result = subprocess.run(["date"], capture_output=True, text=True)
    f.write("\nCurrent Date and Time: ")
    f.write(result.stdout)

    result = subprocess.run(["whoami"], capture_output=True, text=True)
    f.write("Current Logged in User: ")
    f.write(result.stdout)

    result = subprocess.run(["hostname"], capture_output=True, text=True)
    f.write("Hostname: ")
    f.write(result.stdout)

    result = subprocess.run(["pwd"], capture_output=True, text=True)
    f.write("Current Working Directory: ")
    f.write(result.stdout)

    result = subprocess.run(["df", "-h"], capture_output=True, text=True)
    f.write("Available Disk Space:\n")
    f.write(result.stdout)

    result = subprocess.run(["vm_stat"], capture_output=True, text=True)
    f.write("Available Memory:\n")
    f.write(result.stdout)

    result = subprocess.run(["uptime"], capture_output=True, text=True)
    f.write("System Uptime:\n")
    f.write(result.stdout)