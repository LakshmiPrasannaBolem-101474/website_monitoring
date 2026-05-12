import requests
import time
from datetime import datetime
def load_websites():
    with open("websites.txt", "r") as file:
        websites = file.readlines()
    return [site.strip() for site in websites]
def check_website(url):
    try:
        start_time = time.time()

        response = requests.get(url, timeout=5)

        end_time = time.time()
        response_time = round((end_time - start_time) * 1000, 2)

        if response.status_code == 200:
            status = "UP"
        else:
            status = "DOWN"

        return status, response_time, response.status_code

    except requests.exceptions.RequestException:
        return "DOWN", None, "Connection Failed"


def log_result(url, status, response_time, status_code):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = f"{timestamp} | {url} | Status: {status} | Response Time: {response_time} ms | Code: {status_code}\n"

    with open("health_log.txt", "a") as log_file:
        log_file.write(log_entry)

def main():
    print("Website Health Monitoring Tool Started\n")

    websites = load_websites()

    for site in websites:
        status, response_time, status_code = check_website(site)

        print(f"{site} -> {status}")

        log_result(site, status, response_time, status_code)

    print("\nResults saved in health_log.txt")
if __name__ == "__main__":
    main()
    
