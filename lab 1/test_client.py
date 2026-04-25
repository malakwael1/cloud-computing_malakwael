import requests
import time

URL = "http://localhost:5000/"  # change if needed

with open("results.txt", "w") as f:
    for i in range(50):  # number of requests
        start = time.time()

        try:
            response = requests.get(URL)
        except Exception as e:
            print("Request failed:", e)
            continue

        end = time.time()

        latency_ms = (end - start) * 1000

        f.write(f"Time per request: {latency_ms}\n")

        print(f"Request {i+1}: {latency_ms:.2f} ms")