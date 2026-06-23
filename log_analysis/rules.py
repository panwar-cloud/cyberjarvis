def brute_force_rule(ip_counts, threshold=3):

    alerts = []

    for ip, count in ip_counts.items():

        if count >= threshold:

            alerts.append(
                f"Brute Force Alert: {ip} ({count} attempts)"
            )

    return alerts