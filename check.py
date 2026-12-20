import requests
import time
import sys
any_down = False
for line in open("sites.txt"):
    url = line.strip()
    try:
        start_time = time.time()
        response = requests.get(url, timeout=5)
        end_time = time.time()
        response_time = (end_time - start_time) * 1000
        if response.status_code < 400:
            print(f"{url} is up and running. Response time: {response_time:.2f} ms")
        else:
            print(f"{url} is down. Status code: {response.status_code} Response time: {response_time:.2f} ms")
            any_down = True
    except requests.exceptions.RequestException as e:
        print(f"{url} is down. Error: {e}")
        any_down = True
if any_down:
    sys.exit(1)
else:
    sys.exit(0)