import sys
import subprocess

with open("ui.txt", "w") as f:

    f.write("User Login Report")
    
    result = subprocess.run(["who"], capture_output=True, text=True)
    f.write("\nAll users currently logged in:\n")
    f.write(result.stdout)

    result = subprocess.run(["who"], capture_output=True, text=True)
    f.write("\nLogin time of each user:\n")
    for line in result.stdout.splitlines():
        data = line.split()
        f.write(data[0] + " " + data[2] + " " + data[3] + "\n")

    result = subprocess.run(["who"], capture_output=True, text=True)
    f.write("\nNumber of logged-in users: ")
    f.write(str(len(result.stdout.splitlines())))

    username = sys.argv[1]
    found = False

    for line in result.stdout.splitlines():
        if line.split()[0] == username:
            found = True
            break

    if found:
        f.write("\nUser " + username + " logged in")
    else:
        f.write("\nUser " + username + " not logged in")

    result = subprocess.run(["last", "-n", "10"], capture_output=True, text=True)
    f.write("\n\nLast 10 user logins:\n")
    f.write(result.stdout)

    result = subprocess.run(["last"], capture_output=True, text=True)
    users = set()

    for line in result.stdout.splitlines():
        if line.strip() != "" and not line.startswith("wtmp"):
            users.add(line.split()[0])

    f.write("\nNumber of unique users who logged in: ")
    f.write(str(len(users)))

    result = subprocess.run(["last", "-n", "1"], capture_output=True, text=True)
    f.write("\nMost recent login:\n")
    f.write(result.stdout)