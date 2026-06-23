def map_to_mitre(alert_type):

    mappings = {

        "brute_force": {
            "id": "T1110",
            "name": "Brute Force"
        },

        "suspicious_network": {
            "id": "T1071",
            "name": "Application Layer Protocol"
        }
    }

    return mappings.get(
        alert_type,
        {
            "id": "Unknown",
            "name": "Unknown Technique"
        }
    )