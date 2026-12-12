import psutil
import time

def get_host_details():
    try:
        host = psutil.users()[0].name
        os = psutil.os.uname().sysname
        up_time = int(time.time() - psutil.boot_time())
        return {
            "host": host,
            "os": os,
            "up_time": up_time
        }
    except Exception as e:
        print(f"Exception occurred while fetching host details: {e}")
        return {}