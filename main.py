from assistant.speech import speak, listen
from assistant.commands import process_command

from network.scanner import scan_host
from network.monitor import monitor_log

from log_analysis.parser import read_logs
from log_analysis.detector import (
    detect_failed_logins,
    count_failed_attempts,
    detect_bruteforce
)

from log_analysis.rules import brute_force_rule
from log_analysis.mitre_mapper import map_to_mitre

from threat_intel.reputation import check_ip
from log_analysis.report import generate_report
from reports.daily_report import generate_daily_report


speak("Cyber Jarvis is online")

latest_alerts = []
latest_suspicious_ips = []

while True:

    command = listen()

    if not command:
        command = input("CyberJarvis> ").lower()

    # ==========================
    # EXIT
    # ==========================

    if any(word in command for word in [
        "exit",
        "goodbye",
        "good bye",
        "stop",
        "shutdown"
    ]):
        speak("Goodbye")
        break

    action = process_command(command)

    # ==========================
    # NETWORK SCAN
    # ==========================

    if action == "scan":

        speak("Starting network scan")

        ports = scan_host("scanme.nmap.org")

        print("\n=== Network Scan Results ===")

        for port, service in ports:
            print(f"Port {port}: {service}")

        speak("Network scan completed")

    # ==========================
    # LOG ANALYSIS
    # ==========================

    elif action == "logs":

        speak("Analyzing logs")

        logs = read_logs("sample_logs/auth.log")

        failed_ips = detect_failed_logins(logs)

        ip_counts = count_failed_attempts(
            failed_ips
        )

        alerts = brute_force_rule(
            ip_counts
        )

        mitre = map_to_mitre(
            "brute_force"
        )

        print(
            f"\nMITRE ATT&CK: "
            f"{mitre['id']} - {mitre['name']}"
        )

        suspicious_ips = detect_bruteforce(
            ip_counts
        )

        latest_alerts = alerts
        latest_suspicious_ips = suspicious_ips

        print("\n=== Log Analysis Results ===")

        for ip, count in ip_counts.items():
            print(
                f"{ip} -> {count}"
            )

        print(
            "\nPotential Brute Force Attackers:"
        )

        for ip in suspicious_ips:
            print(ip)

        print(
            "\nDetection Alerts:"
        )

        for alert in alerts:
            print(alert)

        unique_ips = len(
            set(failed_ips)
        )

        speak(
            f"I found {len(failed_ips)} failed login attempts "
            f"from {unique_ips} unique IP addresses"
        )

        if suspicious_ips:

            speak(
                f"Warning. {len(suspicious_ips)} suspicious IP addresses detected."
            )

        else:

            speak(
                "No suspicious activity detected."
            )

        if alerts:

            speak(
                f"Security alert. {len(alerts)} detection rules triggered."
            )

    # ==========================
    # THREAT INTELLIGENCE
    # ==========================

    elif action == "reputation":

        speak("Checking reputation")

        check_ip("8.8.8.8")

        speak(
            "Reputation check completed"
        )

    # ==========================
    # REPORT GENERATION
    # ==========================

    elif action == "report":

        speak("Generating report")

        ports = scan_host(
            "scanme.nmap.org"
        )

        generate_report(
            ports,
            "8.8.8.8",
            alerts=latest_alerts,
            suspicious_ips=latest_suspicious_ips
        )

        speak(
            "Report generated successfully"
        )

    # ==========================
    # REAL TIME MONITORING
    # ==========================

    elif action == "monitor":

        speak(
            "Starting real time monitoring"
        )

        for line in monitor_log(
            "sample_logs/live.log"
        ):

            print(
                "[LOG]",
                line
            )

            if (
                "failed password"
                in line.lower()
            ):

                print(
                    "[ALERT] Failed Login Detected"
                )

                speak(
                    "Warning. Failed login detected."
                )

    # ==========================
    # DAILY REPORT
    # ==========================

    elif action == "daily_report":

        speak(
            "Generating daily security report"
        )

        generate_daily_report()

        speak(
            "Daily report generated successfully"
        )

    # ==========================
    # UNKNOWN COMMAND
    # ==========================

    else:

        speak(
            "Command not recognized"
        )