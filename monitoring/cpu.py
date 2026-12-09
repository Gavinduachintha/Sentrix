import psutil

def get_cpu_usage():
    try:
        cpu_usage = psutil.cpu_percent(interval=1)
        return cpu_usage
    except Exception as e:
        print(f"Error retrieving CPU usage: {e}")
        return None
    