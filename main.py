from notifications.telegram import get_telegram_updates, send_telegram_message
from monitoring.cpu import get_cpu_usage
from monitoring.ram import get_ram_usage
from monitoring.disk import get_disk_usage


def main():
    updates = get_telegram_updates()
    send_telegram_message("Hello, World!")
    if updates:
        print("Telegram Updates:")
        print(updates)
    else:
        print("No updates received.")


if __name__ == "__main__":
    main()
