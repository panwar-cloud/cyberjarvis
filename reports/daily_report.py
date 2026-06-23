from datetime import datetime


def generate_daily_report():

    try:

        with open(
            "alerts/incidents.txt",
            "r"
        ) as file:

            incidents = file.read()

    except:

        incidents = ""

    high_count = incidents.count("[HIGH]")
    medium_count = incidents.count("[MEDIUM]")

    report = f"""
=== CyberJarvis Daily Security Summary ===

Date: {datetime.now()}

High Risk Incidents: {high_count}

Medium Risk Incidents: {medium_count}

Recommendations:

"""

    if high_count > 0:

        report += (
            "- Investigate all HIGH risk alerts immediately.\n"
        )

    elif medium_count > 0:

        report += (
            "- Continue monitoring suspicious activity.\n"
        )

    else:

        report += (
            "- No security issues detected.\n"
        )

    report += "\n=== Incident Log ===\n\n"

    report += incidents

    with open(
        "reports/daily_security_report.txt",
        "w"
    ) as file:

        file.write(report)

    print(
        "Daily report generated successfully."
    )