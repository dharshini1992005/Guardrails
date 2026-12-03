from datetime import datetime

def log_security_event(event_type, details):

    with open(
        "logs/security_logs.txt",
        "a",
        encoding="utf-8"
    ) as file:

        file.write(
            f"{datetime.now()} | {event_type} | {details}\n"
        )