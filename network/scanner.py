import subprocess

def scan_host(target):

    print(f"\nScanning {target}...\n")

    result = subprocess.run(
        ["nmap", "-F", target],
        capture_output=True,
        text=True
    )

    print(result.stdout)
    import subprocess
import re

def scan_host(target):

    result = subprocess.run(
        ["nmap", "-F", target],
        capture_output=True,
        text=True
    )

    open_ports = []

    for line in result.stdout.splitlines():

        match = re.match(
            r"(\d+)/tcp\s+open\s+(\S+)",
            line
        )

        if match:
            open_ports.append(
                (match.group(1), match.group(2))
            )

    return open_ports