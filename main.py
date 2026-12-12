import time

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
            time.sleep(interval)
            cpu_usage = get_cpu_usage()
            ram_usage = get_ram_usage()
            disk_usage = get_disk_usage()


            message = f"CPU Usage: {cpu_usage}%\nRAM Usage: {ram_usage}%\nDisk Usage: {disk_usage}%"

            # Generate a response from the AI
            ai_response = generate_response(message)


            update = get_telegram_updates()
            send_telegram_message(ai_response)
        except Exception as e:
            print(f"Monitoring error: {e}")
            send_telegram_message(f"Monitoring error: {e}")

        time.sleep(interval)


if __name__ == "__main__":
    main()
