from notifications.telegram import get_telegram_updates, send_telegram_message
from monitoring.cpu import get_cpu_usage
from monitoring.ram import get_ram_usage
from monitoring.disk import get_disk_usage
from agent.bedrock import generate_response


def main():
    cpu_usage = get_cpu_usage()
    ram_usage = get_ram_usage()
    disk_usage = get_disk_usage()


    message = f"CPU Usage: {cpu_usage}%\nRAM Usage: {ram_usage}%\nDisk Usage: {disk_usage}%"

    # Generate a response from the AI
    ai_response = generate_response(message)


    updates = get_telegram_updates()
    send_telegram_message(ai_response)
    if updates:
        print("Telegram Updates:")
        for update in updates:
            response = generate_response(update)
            send_telegram_message(response)
    else:
        print("No updates received.")


if __name__ == "__main__":
    main()
