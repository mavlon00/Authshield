# AuthShield Installation Guide

## Quick Start (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure Telegram Bot

1. Open Telegram and search for **@BotFather**
2. Send `/newbot` and follow the instructions
3. You'll get a **BOT_TOKEN** like: `123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`

### Step 3: Get Your Chat ID

1. Send a message to your new bot
2. Visit this URL (replace TOKEN):
   ```
   https://api.telegram.org/bot{BOT_TOKEN}/getUpdates
   ```
3. Look for `"id": 1234567890` in the response - this is your **CHAT_ID**

### Step 4: Update config.json
```json
{
  "BOT_TOKEN": "YOUR_ACTUAL_TOKEN_HERE",
  "CHAT_ID": "YOUR_ACTUAL_ID_HERE",
  "LOG_FILE": "/var/log/auth.log"
}
```

### Step 5: Test
```bash
python authshield.py config.json
```

You should see:
```
2024-04-22 10:15:30,123 - INFO - Starting AuthShield...
2024-04-22 10:15:30,456 - INFO - Connected to log file...
```

## Production Deployment (Linux)

### Install as a Service

```bash
# 1. Create installation directory
sudo mkdir -p /opt/authshield
sudo cp authshield.py config.json requirements.txt /opt/authshield/

# 2. Install dependencies
cd /opt/authshield
sudo pip install -r requirements.txt

# 3. Set permissions
sudo chown -R root:root /opt/authshield
sudo chmod 755 /opt/authshield/authshield.py

# 4. Install systemd service
sudo cp authshield.service /etc/systemd/system/

# 5. Update service file path if needed
sudo nano /etc/systemd/system/authshield.service

# 6. Enable and start
sudo systemctl daemon-reload
sudo systemctl enable authshield
sudo systemctl start authshield

# 7. Verify
sudo systemctl status authshield
```

### Monitor the Service
```bash
# Check status
sudo systemctl status authshield

# View recent logs
sudo journalctl -u authshield -n 50

# Live logs
sudo journalctl -u authshield -f

# Statistics
sudo journalctl -u authshield --no-pager | grep "ALERT"
```

### Stop/Restart
```bash
sudo systemctl stop authshield
sudo systemctl restart authshield
sudo systemctl disable authshield  # Disable auto-start
```

## Troubleshooting

### Permission Denied on /var/log/auth.log
```bash
# Run authshield with sudo
sudo python authshield.py config.json

# Or adjust permissions (not recommended for production)
sudo chmod 644 /var/log/auth.log
```

### Telegram Bot Not Responding
1. Verify token: `curl https://api.telegram.org/botYOUR_TOKEN/getMe`
2. Check internet connectivity: `ping 8.8.8.8`
3. Review logs: `tail -f logs/authshield.log`

### Service Failing to Start
1. Check syntax errors:
   ```bash
   python -m py_compile authshield.py
   ```
2. Test manually:
   ```bash
   python authshield.py config.json
   ```
3. Check service log:
   ```bash
   sudo journalctl -u authshield -n 100
   ```

### No Alerts Being Triggered
1. Generate test attempts:
   ```bash
   # Attempt wrong password multiple times
   ssh wrong_user@localhost
   ```
2. Check log entries:
   ```bash
   grep "Failed password" /var/log/auth.log | tail -5
   ```
3. Verify threshold settings in config.json
4. Review authshield logs:
   ```bash
   tail -f logs/authshield.log
   ```

## Advanced Configuration

### Custom Log File
Some systems use different paths:
- **Ubuntu/Debian**: `/var/log/auth.log`
- **CentOS/RHEL**: `/var/log/secure`
- **OpenBSD**: `/var/log/authlog`

Update in config.json:
```json
{
  "LOG_FILE": "/var/log/secure"
}
```

### Adjust Sensitivity
For more/fewer alerts:
```json
{
  "THRESHOLD": 3,        // Alert on 3 attempts (more sensitive)
  "TIME_WINDOW": 120,    // Within 2 minutes
  "ALERT_COOLDOWN": 600  // Wait 10 min before alert again
}
```

### Secure Storage
Use environment variables instead of storing secrets in config.json:
```bash
export TELEGRAM_BOT_TOKEN="123456:ABC-..."
export TELEGRAM_CHAT_ID="9876543210"

python authshield.py config.json
```

## Uninstallation

```bash
# Stop service
sudo systemctl stop authshield
sudo systemctl disable authshield

# Remove service file
sudo rm /etc/systemd/system/authshield.service
sudo systemctl daemon-reload

# Remove application
sudo rm -rf /opt/authshield
```

## Next Steps

- Set up log rotation for `logs/authshield.log`
- Configure system alerts (Telegram bot notifications)
- Set up automated response actions
- Monitor performance and adjust thresholds
