from network.connection import get_remote_ips

ips = get_remote_ips()

print("\nDetected IPs:\n")

for ip in ips:
    print(ip)