# AuthShield - Security Log Monitor

A real-time brute-force attack detection system that monitors authentication logs and sends instant alerts via Telegram when suspicious login attempts are detected.

## Features

- 🔍 **Real-time Monitoring** - Continuously monitors SSH authentication logs
- 🚨 **Brute-Force Detection** - Identifies multiple failed login attempts from the same IP
- 📱 **Telegram Alerts** - Instant notifications on suspicious activity
- ⚙️ **Configurable** - Easy JSON configuration without code changes
- 📝 **Comprehensive Logging** - Detailed logs of all security events
- 🛡️ **Production-Ready** - Error handling, validation, cooldown protection
- 🚀 **Easy Deployment** - Systemd service for background operation

## Requirements

- Python 3.7+
- Access to authentication log file (typically `/var/log/auth.log` on Linux)
- Telegram Bot Token and Chat ID
- Linux/Unix system (or Windows with compatible log file)

## Installation

### 1. Clone/Download AuthShield
```bash
cd authshield
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 2. Configure Telegram

1. Create a Telegram bot:
   - Talk to [@BotFather](https://t.me/BotFather) on Telegram
   - Use `/newbot` command
   - Copy your **BOT_TOKEN**

2. Get your Chat ID:
   - Chat with your bot
   - Visit: `https://api.telegram.org/bot{BOT_TOKEN}/getUpdates`
   - Find your **CHAT_ID** in the response

### 3. Update Configuration

Edit `config.json`:
```json
{
  "LOG_FILE": "/var/log/auth.log",
  "BOT_TOKEN": "123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11",
  "CHAT_ID": "1234567890",
  "THRESHOLD": 5,
  "TIME_WINDOW": 60,
  "ALERT_COOLDOWN": 300
}
```

**Configuration Options:**
- `LOG_FILE` - Path to authentication log
- `BOT_TOKEN` - Your Telegram bot token
- `CHAT_ID` - Your Telegram chat ID
- `THRESHOLD` - Number of failed attempts to trigger alert (default: 5)
- `TIME_WINDOW` - Time in seconds to count attempts (default: 60s)
- `ALERT_COOLDOWN` - Minimum time between alerts for same IP (default: 300s)
- `LOG_LEVEL` - Logging level (DEBUG, INFO, WARNING, ERROR)
- `LOG_DIR` - Directory to store logs

### 4. Test Configuration

```bash
python authshield.py config.json
```

You should see:
```
2024-04-22 10:15:30,123 - INFO - Starting AuthShield - Monitoring: /var/log/auth.log
2024-04-22 10:15:30,456 - INFO - Connected to log file, monitoring for brute-force attempts...
```

## Running AuthShield

### Manual Mode
```bash
python authshield.py config.json
```

### As a Systemd Service (Linux)

1. Copy the service file:
```bash
sudo cp authshield.service /etc/systemd/system/
```

2. Edit the service file with your installation path:
```bash
sudo nano /etc/systemd/system/authshield.service
```

3. Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable authshield
sudo systemctl start authshield
```

4. Check status:
```bash
sudo systemctl status authshield
sudo journalctl -u authshield -f  # View logs
```

## Usage

### Check if Running
```bash
ps aux | grep authshield
```

### View Logs
```bash
tail -f logs/authshield.log
journalctl -u authshield -f  # If using systemd
```

### Stop Service
```bash
sudo systemctl stop authshield
# Or manually: Ctrl+C
```

## How It Works

1. **Monitors** `/var/log/auth.log` for failed login attempts
2. **Extracts** IP addresses from "Failed password" entries
3. **Counts** attempts per IP within the TIME_WINDOW
4. **Triggers** alert when THRESHOLD is reached
5. **Sends** formatted message to Telegram
6. **Implements** ALERT_COOLDOWN to prevent spam

### Example Alert
```
🚨 **BRUTE-FORCE ALERT**
IP Address: 192.168.1.100
Attempts: 5 in 60s
Time: 2024-04-22 10:15:30
```

## Environment Variables (Optional)

You can override config values with environment variables:
```bash
export TELEGRAM_BOT_TOKEN="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
export TELEGRAM_CHAT_ID="1234567890"
export AUTH_LOG_FILE="/var/log/auth.log"

python authshield.py config.json
```

## Troubleshooting

### "Config file not found"
- Ensure `config.json` exists in the same directory
- Use full path: `python authshield.py /path/to/config.json`

### "Log file not found"
- Check that `/var/log/auth.log` exists
- Verify permissions: `sudo cat /var/log/auth.log`
- Update `LOG_FILE` in config for different log location

### "Telegram alert failed"
- Verify BOT_TOKEN and CHAT_ID are correct
- Test: `curl https://api.telegram.org/bot{BOT_TOKEN}/getMe`
- Check internet connectivity

### No alerts being sent
- Increase `THRESHOLD` or decrease `TIME_WINDOW` for testing
- Check logs: `tail -f logs/authshield.log`
- Verify failed login attempts in log file: `grep "Failed password" /var/log/auth.log`

## Security Notes

- 🔐 Keep `config.json` secure (contains sensitive tokens)
- 🚫 Don't commit `config.json` to version control
- 📋 Use `.gitignore` to exclude: `config.json`, `logs/`
- 👤 Run with minimal required permissions

## License

MIT License - Feel free to use and modify

## Support

For issues or suggestions, check the logs and ensure:
1. Authentication log file is readable
2. Telegram credentials are valid
3. Network connectivity is stable
4. Python dependencies are installed
