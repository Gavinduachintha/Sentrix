import time

from monitoring.processes import get_process_info
from monitoring.user_details import get_host_details
from notifications.telegram import get_telegram_updates, send_telegram_message
from monitoring.cpu import get_cpu_usage
from monitoring.ram import get_ram_usage
from monitoring.disk import get_disk_usage
from agent.bedrock import generate_response

interval = 3600  # 1 hour in seconds

def main():
    running = True
    while running:
        try:
            cpu_usage = get_cpu_usage()
            ram_usage = get_ram_usage()
            disk_usage = get_disk_usage()
            process_info = get_process_info()
            host_details = get_host_details()

            if cpu_usage > 60 or ram_usage > 80 or disk_usage > 90:
                message = f"CPU Usage: {cpu_usage}%\nRAM Usage: {ram_usage}%\nDisk Usage: {disk_usage}%\nProcess Info: {process_info}\nUser Details: {host_details}"
                ai_response = generate_response(message)
                send_telegram_message(ai_response)
            else:
                message = f"CPU Usage: {cpu_usage}%\nRAM Usage: {ram_usage}%\nDisk Usage: {disk_usage}%\nProcess Info: {process_info}\nUser Details: {host_details}"

                # Generate a response from the AI
                ai_response = generate_response(message)
                send_telegram_message(ai_response)

                
        except Exception as e:
            print(f"Monitoring error: {e}")
            send_telegram_message(f"Monitoring error: {e}")

        time.sleep(interval)


if __name__ == "__main__":
    main()
