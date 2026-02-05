import requests
import threading

lock = threading.Lock()

from urllib.parse import urlparse, parse_qs, urlencode
from payloads import SQL_PAYLOADS
from detector import is_sql_error
from logger import log_vulnerability
from rate_limiter import rate_limit


def load_targets(file_path="targets.txt"):
    with open(file_path, "r") as f:
        return [
            line.strip()
            for line in f.readlines()
            if line.strip() and not line.startswith("#")
        ]

def scan_url(url):
    print(f"[INFO] Scanning: {url}")

    parsed_url = urlparse(url)
    params = parse_qs(parsed_url.query)

    if not params:
        print("[INFO] No parameters found - skipping.")
        return

    for param in params:
        original_value = params[param][0]

        for payload in SQL_PAYLOADS:
            injected_params = params.copy()
            injected_params[param] = original_value + payload

            new_query = urlencode(injected_params, doseq=True)
            test_url = (
                f"{parsed_url.scheme}://"
                f"{parsed_url.netloc}"
                f"{parsed_url.path}?"
                f"{new_query}"
            )
            try:
                response = requests.get(test_url, timeout=5)
                rate_limit()

                if is_sql_error(response.text):
                    with lock:
                        print(f"[VULNERABLE] Parameter: {param}")
                        print(f"Payload: {payload}")
                        print(f"URL: {test_url}\n")

                        log_vulnerability(
                            url=test_url,
                            parameter=param,
                            payload=payload
                        )
            except requests.RequestException:
                print(f"[ERROR] Request failed: {e}")

def main():
    targets = load_targets()

    if not targets:
        print("[ERROR] No targets found.")
        return

    threads = []
    MAX_THREADS = 5

    for target in targets:
        if len(threads) >= MAX_THREADS:
            for t in threads:
                t.join()
            threads = []

        t = threading.Thread(target=scan_url, args=(target,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()



if __name__ == "__main__":
    main()
