from datetime import datetime
from collections import Counter

logs = [
    "192.168.1.1 2023-10-01 10:00:00 200",
    "192.168.1.2 2023-10-01 10:05:00 404",
    "192.168.3.1 2023-10-01 10:10:00 500",
    "10.0.0.1 2023-10-01 10:15:00 200",
    "192.168.1.2 2023-10-01 10:20:00 200"
]

# Список IP‑адресов.
ip_addresses = [log.split()[0] for log in logs]
print("IP‑адреса:", ip_addresses)

# Уникальные IP‑адреса.
unique_ips = list(set(ip_addresses))
print("Уникальные IP‑адреса:", unique_ips)

# Подсчёт статусов.
statuses = [log.split()[-1] for log in logs]
status_counts = dict(Counter(statuses))
print("Количество статусов:", status_counts)

# Самое раннее и позднее время.
times = [
    datetime.strptime(f"{log.split()[1]} {log.split()[2]}", "%Y-%m-%d %H:%M:%S")
    for log in logs
]
earliest = min(times).strftime("%Y-%m-%d %H:%M:%S")
latest = max(times).strftime("%Y-%m-%d %H:%M:%S")
print("Самое раннее посещение:", earliest)
print("Самое позднее посещение:", latest)
