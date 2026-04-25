import matplotlib.pyplot as plt
import re

times = []

with open("results.txt", "r") as f:
    for line in f:
        match = re.search(r"Time per request:\s+([\d.]+)", line)
        if match:
            times.append(float(match.group(1)))

plt.hist(times, bins=10)
plt.title("Response Time Distribution (Tail Latency)")
plt.xlabel("Time (ms)")
plt.ylabel("Frequency")
plt.show()