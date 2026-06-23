def generate_report(ports, ip, alerts=None, suspicious_ips=None):

    with open("reports/security_report.txt", "w") as report:

        report.write("=== CyberJarvis Security Report ===\n\n")

        report.write("Open Ports:\n")

        for port, service in ports:
            report.write(f"{port} : {service}\n")

        report.write("\nThreat Intelligence:\n")
        report.write(f"Checked IP: {ip}\n")

        report.write("\nDetection Alerts:\n")

        if alerts:
            for alert in alerts:
                report.write(f"{alert}\n")
        else:
            report.write("No alerts detected\n")

        report.write("\nSuspicious IPs:\n")

        if suspicious_ips:
            for suspicious_ip in suspicious_ips:
                report.write(f"{suspicious_ip}\n")
        else:
            report.write("None\n")

    print("\nReport saved to reports/security_report.txt")