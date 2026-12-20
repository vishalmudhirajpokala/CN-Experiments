import subprocess
import platform

# Experiment 1: network configuration and diagnostic commands
if platform.system() == "Windows":
    commands = [
        "ipconfig",
        "ipconfig /all",
        "ping -n 4 127.0.0.1",
        "ping -n 4 192.168.1.1",
        "ping -n 4 8.8.8.8",
        "nslookup google.com",
        "tracert -h 10 google.com",
        "getmac",
    ]
else:
    print("Note: run this on Windows for the lab output.")
    commands = [
        "ip addr",
        "ping -c 4 127.0.0.1",
        "ping -c 4 8.8.8.8",
        "nslookup google.com",
    ]

for cmd in commands:
    print("=" * 60)
    print("Command:", cmd)
    print("=" * 60)
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr)
