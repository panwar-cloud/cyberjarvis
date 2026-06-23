from datetime import datetime


def create_incident (
    ip,
    risk,
    country,
    owner,
    summary,
    mitre
):

    with open(
        "alerts/incidents.txt",
        "a"
    ) as file:

        file.write(
            f"\n[{risk}] "
            f"{datetime.now()}\n"
        )

        file.write(
            f"IP: {ip}\n"
        )

        file.write(
            f"Country: {country}\n"
        )

        file.write(
            f"Owner: {owner}\n"
        )
        file.write(
    f"MITRE: {mitre['id']} - {mitre['name']}\n"
)
        file.write(
            f"Summary: {summary}\n"
        )

        file.write(
            "-" * 40 + "\n"
        )