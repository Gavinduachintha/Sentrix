import psutil

def get_process_info():
    try:
        process_info = []
        for proc in psutil.process_iter(['pid', 'name', 'username']):
            process_info.append(proc.info)
        return process_info
    except Exception as e:
        print(f"Error retrieving process information: {e}")
        return None