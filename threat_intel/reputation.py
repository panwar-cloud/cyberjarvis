import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("VT_API_KEY")


def check_ip(ip):

    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"

    headers = {
        "x-apikey": API_KEY
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        data = response.json()

        stats = data["data"]["attributes"]["last_analysis_stats"]

        malicious = stats.get("malicious", 0)
        suspicious = stats.get("suspicious", 0)

        print("\n=== VirusTotal Lookup ===")
        print(f"IP Address: {ip}")
        print(f"Malicious Engines: {malicious}")
        print(f"Suspicious Engines: {suspicious}")
        print(
            f"Reputation Score: "
            f"{data['data']['attributes'].get('reputation', 0)}"
        )
        print(
            f"Country: "
            f"{data['data']['attributes'].get('country', 'Unknown')}"
        )
        print(
            f"ASN Owner: "
            f"{data['data']['attributes'].get('as_owner', 'Unknown')}"
        )

        if malicious > 0:
            print("Status: HIGH RISK")

        elif suspicious > 0:
            print("Status: SUSPICIOUS")

        else:
            print("Status: CLEAN")

        return {
            "ip": ip,
            "malicious": malicious,
            "suspicious": suspicious,
            "country": data["data"]["attributes"].get(
                "country",
                "Unknown"
            ),
            "owner": data["data"]["attributes"].get(
                "as_owner",
                "Unknown"
            )
        }

    except Exception as e:

        print("VirusTotal Error:", e)

        return {
            "ip": ip,
            "malicious": 0,
            "suspicious": 0,
            "country": "Unknown",
            "owner": "Unknown"
        }