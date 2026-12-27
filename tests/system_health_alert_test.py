# Reduced thresholds for testing alert conditions.
# This script is only for demonstration purposes.

import psutil
from datetime import datetime

print("System Health Monitoring")
print("Time:", datetime.now())

# Check CPU usage
cpu = psutil.cpu_percent(interval=1)
print("CPU Usage:", cpu, "%")

if cpu > 0:
    print("Alert: High CPU usage")

# Check memory usage
memory = psutil.virtual_memory().percent
print("Memory Usage:", memory, "%")

if memory > 10:
    print("Alert: High memory usage")

# Check disk usage
disk = psutil.disk_usage("/").percent
print("Disk Usage:", disk, "%")

if disk > 0:
    print("Alert: High disk usage")

# Check running processes
processes = len(psutil.pids())
print("Running Processes:", processes)

if processes > 10:
    print("Alert: Too many running processes")

print("System health check completed")
