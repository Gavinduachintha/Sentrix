import psutil

def get_disk_usage():
    try:
        disk_usage = psutil.disk_usage('/').percent
        return disk_usage
    except Exception as e:
        print(f"Error retrieving disk usage: {e}")
        return None