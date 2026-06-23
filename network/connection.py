import subprocess
import re


def get_remote_ips():

    result = subprocess.run(
        ["lsof", "-i", "-n", "-P"],
        capture_output=True,
        text=True
    )

    lines = result.stdout.splitlines()

    ips = set()

    for line in lines:

        matches = re.findall(
            r"(\d+\.\d+\.\d+\.\d+)",
            line
        )

        for ip in matches:

            if not ip.startswith("127."):
                ips.add(ip)

    return list(ips)