from notifications.telegram import get_telegram_updates, send_telegram_message
from monitoring.cpu import get_cpu_usage
from monitoring.ram import get_ram_usage
from monitoring.disk import get_disk_usage


def main():
    cpu_usage = get_cpu_usage()
    ram_usage = get_ram_usage()
    disk_usage = get_disk_usage()

    
    message = (
        "🖥️ <b>SENTRIX | SYSTEM MONITOR</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "📊 <b>SERVER RESOURCE USAGE</b>\n\n"
        f"⚡ CPU Usage     : <b>{cpu_usage}%</b>\n"
        f"🧠 RAM Usage     : <b>{ram_usage}%</b>\n"
        f"💾 Disk Usage    : <b>{disk_usage}%</b>\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "🤖 <i>Sentrix Monitoring System</i>"
    )

    updates = get_telegram_updates()
    send_telegram_message(message)
    if updates:
        print("Telegram Updates:")
        print(updates)
    else:
        print("No updates received.")


if __name__ == "__main__":
    main()
