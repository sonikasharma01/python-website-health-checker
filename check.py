import requests
import time
import sys
any_down = False
results = []
for line in open("sites.txt"):
    url = line.strip()
    try:
        start_time = time.time()
        response = requests.get(url, timeout=5)
        end_time = time.time()
        response_time = (end_time - start_time) * 1000
        if response.status_code < 400:
            results.append((url,"UP", response.status_code, response_time))
           
        else:
            results.append((url, "DOWN", response.status_code, response_time))
            any_down = True
    except requests.exceptions.RequestException as e:
        print(f"{url} is down. Error: {e}")
        results.append((url, "DOWN", "ERROR", None))
        any_down = True

print("\nWebsite Health Check Results")
print("-" * 75)
print(f"{'Website':<35} {'Status':<10} {'Code':<10} {'Time (ms)':<15}")
print("-" * 75)
for url, status, code, response_time in results:
    time_display = "N/A" if response_time is None else f"{response_time:.2f}"
    print(f"{url:<35} {status:<10} {str(code):<10} {time_display:<15}")

if any_down:
    sys.exit(1)
else:
    sys.exit(0)