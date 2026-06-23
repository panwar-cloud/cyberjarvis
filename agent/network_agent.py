import time

from network.connection import get_remote_ips
from threat_intel.reputation import check_ip

from alerts.writer import create_incident
from log_analysis.decision import decide_risk
from agent.summarizer import generate_summary
from assistant.speech import speak
from log_analysis.mitre_mapper import map_to_mitre


known_ips = set()

# Load previously alerted IPs

try:

    with open(
        "alerts/known_threats.txt",
        "r"
    ) as file:

        seen_alerts = set(
            line.strip()
            for line in file
        )

except:

    seen_alerts = set()


print("CyberJarvis Network Agent Started...\n")

while True:

    current_ips = set(get_remote_ips())

    new_ips = current_ips - known_ips

    for ip in new_ips:

        print(f"\n[NEW CONNECTION] {ip}")

        result = check_ip(ip)

        risk = decide_risk(
            result["malicious"],
            result["suspicious"]
        )

        print(f"Risk Level: {risk}")

        if risk != "LOW":

            if ip not in seen_alerts:

                seen_alerts.add(ip)

                # Save learned threat

                with open(
                    "alerts/known_threats.txt",
                    "a"
                ) as file:

                    file.write(ip + "\n")

                summary = generate_summary(
                    result["ip"],
                    risk,
                    result["country"],
                    result["owner"]
                )
                mitre = map_to_mitre(
                 "suspicious_network"
               )

                create_incident(
                    result["ip"],
                    risk,
                    result["country"],
                    result["owner"],
                    summary,
                    mitre
                )

                print(
                    f"[{risk} ALERT] Incident created for {ip}"
                )

                owner = result["owner"] or "Unknown"

                speak(
                    f"Warning. {risk} risk connection detected from {owner}"
                )

            else:

                print(
                    f"[INFO] Alert already created for {ip}"
                )

        else:

            print(
                f"[INFO] Connection appears safe: {ip}"
            )

    known_ips = current_ips

    time.sleep(30)