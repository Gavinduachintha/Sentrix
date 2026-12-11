import time
import psutil
import platform

def get_system_metrics():
    metrics = {
        "cpu_usage": psutil.cpu_percent(interval=1),
        "ram_usage": psutil.virtual_memory().percent,
        "memory_available": psutil.virtual_memory().available,
        "disk_usage": psutil.disk_usage('/').percent,
        "up_time": int(time.time() - psutil.boot_time()),
    }
    return metrics