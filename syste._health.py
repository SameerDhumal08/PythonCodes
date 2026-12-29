
import psutil
import platform
from datetime import datetime

def system_health():

    print("\n====== SYSTEM HEALTH MONITOR ======")

    print("Date:", datetime.now())
    print("OS:", platform.system())
    print("Machine:", platform.machine())

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')

    print("\nCPU Usage:", cpu, "%")
    print("RAM Usage:", memory.percent, "%")
    print("RAM Available:", round(memory.available / (1024**3), 2), "GB")
    print("Disk Usage:", disk.percent, "%")

    print("\n====== HEALTH STATUS ======")

    if cpu > 80:
        print("WARNING: High CPU usage")

    if memory.percent > 80:
        print("WARNING: High RAM usage")

    if disk.percent > 80:
        print("WARNING: Low disk space")

    if cpu <= 80 and memory.percent <= 80 and disk.percent <= 80:
        print("System Status: HEALTHY")

    print("\nMonitoring completed!")

system_health()