import time
import re
import requests
from collections import defaultdict

LOG_FILE = "/var/log/auth.log"  # change if needed

BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

FAILED_LOGIN_PATTERN = re.compile(r"Failed password for .* from (\d+\.\d+\.\d+\.\d+)")

THRESHOLD = 5  # attempts before alert
TIME_WINDOW = 60  # seconds

attempts = defaultdict(list)


def send_telegram_alert(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=payload)


def monitor_logs():
    with open(LOG_FILE, "r") as file:
        file.seek(0, 2)  # go to end

        while True:
            line = file.readline()
            if not line:
                time.sleep(0.5)
                continue

            match = FAILED_LOGIN_PATTERN.search(line)
            if match:
                ip = match.group(1)
                now = time.time()

                attempts[ip].append(now)

                # Remove old attempts outside time window
                attempts[ip] = [
                    t for t in attempts[ip] if now - t < TIME_WINDOW
                ]

                if len(attempts[ip]) >= THRESHOLD:
                    alert_msg = f"🚨 Brute-force detected from IP: {ip}"
                    print(alert_msg)
                    send_telegram_alert(alert_msg)
                    attempts[ip].clear()


if __name__ == "__main__":
    monitor_logs()