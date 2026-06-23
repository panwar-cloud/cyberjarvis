def generate_summary(
    ip,
    risk,
    country,
    owner
):

    if risk == "HIGH":

        return (
            f"High-risk connection detected from {ip}. "
            f"The address belongs to {owner} "
            f"located in {country}. "
            f"Immediate investigation is recommended."
        )

    elif risk == "MEDIUM":

        return (
            f"Suspicious connection detected from {ip}. "
            f"The address belongs to {owner}. "
            f"Further monitoring is recommended."
        )

    return (
        f"Connection from {ip} appears normal."
    )