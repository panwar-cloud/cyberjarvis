def process_command(command):

    command = command.lower()

    if "scan" in command:
        return "scan"

    elif "log" in command:
        return "logs"

    elif "monitor" in command:
        return "monitor"

    elif "reputation" in command:
        return "reputation"

    elif "report" in command:
        return "report"
    elif (
    "daily report" in command
    or "security summary" in command
):
       return "daily_report"

    return "unknown"