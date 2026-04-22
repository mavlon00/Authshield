#!/usr/bin/env python3
"""
AuthShield - Security Log Monitor for Brute-Force Detection
Monitors authentication logs and sends alerts for suspicious activity
"""

import time
import re
import json
import logging
import sys
import os
from collections import defaultdict
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    print("Error: 'requests' library not installed. Run: pip install -r requirements.txt")
    sys.exit(1)


class AuthShield:
    """Main security monitoring class"""

    def __init__(self, config_path="config.json"):
        """Initialize AuthShield with configuration"""
        self.config = self._load_config(config_path)
        self._setup_logging()
        self.attempts = defaultdict(list)
        self.alert_cooldown = {}

    def _load_config(self, config_path):
        """Load configuration from JSON file"""
        try:
            if not os.path.exists(config_path):
                logging.error(f"Config file not found: {config_path}")
                sys.exit(1)

            with open(config_path, "r") as f:
                config = json.load(f)

            # Override with environment variables if present
            config["BOT_TOKEN"] = os.getenv("TELEGRAM_BOT_TOKEN", config.get("BOT_TOKEN"))
            config["CHAT_ID"] = os.getenv("TELEGRAM_CHAT_ID", config.get("CHAT_ID"))
            config["LOG_FILE"] = os.getenv("AUTH_LOG_FILE", config.get("LOG_FILE"))

            return config
        except json.JSONDecodeError as e:
            logging.error(f"Invalid JSON in config file: {e}")
            sys.exit(1)
        except Exception as e:
            logging.error(f"Error loading config: {e}")
            sys.exit(1)

    def _setup_logging(self):
        """Configure logging system"""
        log_dir = self.config.get("LOG_DIR", "logs")
        Path(log_dir).mkdir(exist_ok=True)
        log_file = os.path.join(log_dir, "authshield.log")

        logging.basicConfig(
            level=getattr(logging, self.config.get("LOG_LEVEL", "INFO")),
            format="%(asctime)s - %(levelname)s - %(message)s",
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(),
            ],
        )

    def _validate_config(self):
        """Validate required configuration"""
        required = ["LOG_FILE", "BOT_TOKEN", "CHAT_ID", "THRESHOLD", "TIME_WINDOW"]
        missing = [key for key in required if not self.config.get(key)]

        if missing:
            logging.error(f"Missing config values: {', '.join(missing)}")
            return False

        if self.config.get("BOT_TOKEN") == "YOUR_BOT_TOKEN":
            logging.error("Telegram BOT_TOKEN not configured!")
            return False

        if self.config.get("CHAT_ID") == "YOUR_CHAT_ID":
            logging.error("Telegram CHAT_ID not configured!")
            return False

        return True

    def send_telegram_alert(self, message):
        """Send alert via Telegram"""
        try:
            url = f"https://api.telegram.org/bot{self.config['BOT_TOKEN']}/sendMessage"
            payload = {"chat_id": self.config["CHAT_ID"], "text": message}
            response = requests.post(url, data=payload, timeout=5)
            response.raise_for_status()
            logging.info(f"Alert sent via Telegram: {message[:50]}...")
        except requests.exceptions.RequestException as e:
            logging.error(f"Failed to send Telegram alert: {e}")
        except Exception as e:
            logging.error(f"Unexpected error sending alert: {e}")

    def monitor_logs(self):
        """Monitor log file for suspicious activity"""
        log_file = self.config["LOG_FILE"]
        pattern = re.compile(self.config.get("FAILED_LOGIN_PATTERN", r"Failed password for .* from (\d+\.\d+\.\d+\.\d+)"))
        threshold = self.config["THRESHOLD"]
        time_window = self.config["TIME_WINDOW"]
        cooldown = self.config.get("ALERT_COOLDOWN", 300)

        logging.info(f"Starting AuthShield - Monitoring: {log_file}")

        try:
            with open(log_file, "r") as file:
                file.seek(0, 2)  # Go to end of file
                logging.info("Connected to log file, monitoring for brute-force attempts...")

                while True:
                    line = file.readline()

                    if not line:
                        time.sleep(0.5)
                        continue

                    match = pattern.search(line)
                    if match:
                        ip = match.group(1)
                        now = time.time()

                        self.attempts[ip].append(now)

                        # Remove old attempts outside time window
                        self.attempts[ip] = [t for t in self.attempts[ip] if now - t < time_window]

                        # Check if threshold exceeded
                        if len(self.attempts[ip]) >= threshold:
                            # Check cooldown to avoid spam
                            last_alert = self.alert_cooldown.get(ip, 0)
                            if now - last_alert > cooldown:
                                alert_msg = (
                                    f"🚨 **BRUTE-FORCE ALERT**\n"
                                    f"IP Address: {ip}\n"
                                    f"Attempts: {len(self.attempts[ip])} in {time_window}s\n"
                                    f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
                                )
                                logging.warning(f"ALERT: {alert_msg.replace(chr(10), ' | ')}")
                                self.send_telegram_alert(alert_msg)
                                self.alert_cooldown[ip] = now
                                self.attempts[ip].clear()

        except FileNotFoundError:
            logging.error(f"Log file not found: {log_file}")
            sys.exit(1)
        except KeyboardInterrupt:
            logging.info("AuthShield stopped by user")
            sys.exit(0)
        except Exception as e:
            logging.error(f"Unexpected error: {e}")
            sys.exit(1)

    def run(self):
        """Start AuthShield"""
        if not self._validate_config():
            sys.exit(1)
        self.monitor_logs()


def main():
    """Entry point"""
    config_path = sys.argv[1] if len(sys.argv) > 1 else "config.json"
    shield = AuthShield(config_path)
    shield.run()


if __name__ == "__main__":
    main()
