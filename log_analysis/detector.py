import re

def detect_failed_logins(logs):
    failed_ips = []

    for line in logs:
        if "Failed password" in line:

            match = re.search(
                r"from (\d+\.\d+\.\d+\.\d+)",
                line
            )

            if match:
                failed_ips.append(match.group(1))

    return failed_ips
def count_failed_attempts(ip_list):

    counts = {}

    for ip in ip_list:

        if ip in counts:
            counts[ip] += 1
        else:
            counts[ip] = 1

    return counts
def detect_bruteforce(ip_counts, threshold=3):

    suspicious_ips = []

    for ip, count in ip_counts.items():

        if count >= threshold:
            suspicious_ips.append(ip)

    return suspicious_ips
def detect_bruteforce(ip_counts, threshold=3):

    suspicious_ips = []

    for ip, count in ip_counts.items():

        if count >= threshold:
            suspicious_ips.append(ip)

    return suspicious_ips