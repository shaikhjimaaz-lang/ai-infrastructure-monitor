
import psutil
import platform
import csv
import time
from datetime import datetime

INTERVAL_SECONDS = 10
THRESHOLD = 85


def save_metrics(timestamp, cpu, ram, disk):
    with open("metrics.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow([
                "Timestamp", "CPU Usage", "RAM Usage", "Disk Usage"
            ])

        writer.writerow([timestamp, cpu, ram, disk])


def save_alert(timestamp, resource, usage):
    with open("alerts.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow([
                "Timestamp", "Resource", "Usage", "Threshold"
            ])

        writer.writerow([timestamp, resource, usage, THRESHOLD])


def check_alerts(timestamp, cpu, ram, disk):
    resources = {
        "CPU": cpu,
        "RAM": ram,
        "Disk": disk
    }

    for resource, usage in resources.items():
        if usage > THRESHOLD:
            print(f"WARNING: High {resource} usage: {usage}%")
            save_alert(timestamp, resource, usage)


def collect_metrics():
    print("\n" + "=" * 45)
    print("       AI INFRASTRUCTURE MONITOR")
    print("=" * 45)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"Time: {timestamp}")
    print(f"System: {platform.system()}")
    print(f"Hostname: {platform.node()}")

    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    save_metrics(timestamp, cpu_usage, memory.percent, disk.percent)

    print("\n--- SYSTEM HEALTH ---")
    print(f"CPU Usage: {cpu_usage}%")
    print(f"RAM Usage: {memory.percent}%")
    print(f"RAM Available: {memory.available / (1024 ** 3):.2f} GB")
    print(f"Disk Usage: {disk.percent}%")
    print(f"Disk Free: {disk.free / (1024 ** 3):.2f} GB")

    print("\n--- HEALTH STATUS ---")

    check_alerts(
        timestamp,
        cpu_usage,
        memory.percent,
        disk.percent
    )

    print("Monitoring cycle completed.")
    print("=" * 45)


if __name__ == "__main__":
    print("Starting continuous infrastructure monitoring...")
    print("Press CTRL + C to stop.\n")

    try:
        while True:
            collect_metrics()
            print(f"Next check in {INTERVAL_SECONDS} seconds...")
            time.sleep(INTERVAL_SECONDS)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

