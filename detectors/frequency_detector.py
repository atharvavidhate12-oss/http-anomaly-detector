from collections import defaultdict

THRESHOLD = 10  # requests per minute

def detect_frequency(logs):
    ip_hits = defaultdict(list)
    alerts = []

    for log in logs:
        ip_hits[log["ip"]].append(log["time"])

    for ip, times in ip_hits.items():
        times.sort()
        for i in range(len(times)):
            count = sum(
                1 for t in times
                if 0 <= (t - times[i]).seconds <= 60
            )
            if count > THRESHOLD:
                alerts.append((ip, count))
                break

    return alerts
