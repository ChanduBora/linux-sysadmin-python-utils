import psutil

def check_health():
cpu = psutil.cpu_percent(interval=1)
mem = psutil.virtual_memory()

print("--- Linux System Status ---")

print(f"CPU Usage: {cpu}%)")
print(f"Memory Usage: {mem.percent}%)")

if

check_health()
