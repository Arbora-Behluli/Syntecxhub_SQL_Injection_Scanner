from datetime import datetime

LOG_FILE = "scan_results.log"


def log_vulnerability(url, parameter, payload):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = (
        f"[{timestamp}] VULNERABLE\n"
        f"URL: {url}\n"
        f"Parameter: {parameter}\n"
        f"Payload: {payload}\n"
        f"{'-'*50}\n"
    )

    with open(LOG_FILE, "a") as f:
        f.write(log_entry)