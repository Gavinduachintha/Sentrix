import psutil

def get_ram_usage():
    try:
        ram_usage = psutil.virtual_memory().percent
        return ram_usage
    except Exception as e:
        print(f"Error retrieving RAM usage: {e}")
        return None
    