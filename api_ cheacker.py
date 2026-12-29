
import requests
import time
from datetime import datetime

APIS = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.python.org",
    "https://httpbin.org/status/500",
    "https://httpbin.org/delay/3"
]

def check_api(url):

    start_time = time.time()

    try:
        response = requests.get(url, timeout=5)

        response_time = round(
            (time.time() - start_time) * 1000, 2
        )

        status = "UP" if response.ok else "DOWN"

        return {
            "url": url,
            "status": status,
            "status_code": response.status_code,
            "response_time": response_time
        }

    except requests.exceptions.Timeout:
        return {
            "url": url,
            "status": "TIMEOUT",
            "status_code": "N/A",
            "response_time": "N/A"
        }

    except requests.exceptions.RequestException as error:
        return {
            "url": url,
            "status": "ERROR",
            "status_code": "N/A",
            "response_time": "N/A"
        }


def main():

    print("\n===== API HEALTH MONITOR =====")
    print("Time:", datetime.now())

    results = []

    for api in APIS:
        result = check_api(api)
        results.append(result)

        print("\nAPI:", result["url"])
        print("Status:", result["status"])
        print("HTTP Code:", result["status_code"])
        print("Response Time:", result["response_time"], "ms")

    with open("api_report.txt", "w") as file:
        for result in results:
            file.write(str(result) + "\n")

    print("\nReport saved: api_report.txt")


if __name__ == "__main__":
    main()
