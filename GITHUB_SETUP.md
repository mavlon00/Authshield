# GitHub Setup & Deployment Guide for AuthShield

## Step 1: Initialize Git Repository

```bash
cd "c:\Users\mavlo\OneDrive\Desktop\log monitor"
git init
git add .
git commit -m "Initial commit: AuthShield security monitoring system"
```

## Step 2: Create a GitHub Repository

1. Go to [GitHub.com](https://github.com/new)
2. Click **New repository**
3. Fill in:
   - **Repository name**: `authshield` (or your preferred name)
   - **Description**: "Real-time brute-force SSH attack detection with Telegram alerts"
   - **Public** or **Private** (your choice)
   - Check: **Add a README file** (uncheck - we have one)
   - Check: **Add .gitignore** (uncheck - we have one)
4. Click **Create repository**

## Step 3: Add Remote & Push

After creating the repo on GitHub, you'll see instructions. Run:

```bash
cd "c:\Users\mavlo\OneDrive\Desktop\log monitor"

# Add the remote (replace USERNAME/REPO with your GitHub URL)
git remote add origin https://github.com/USERNAME/authshield.git
git branch -M main
git push -u origin main
```

## Step 4: Verify on GitHub

Visit `https://github.com/USERNAME/authshield` - Your code should be there!

---

## What Gets Uploaded

✅ **Included**:
- `authshield.py` - Main application
- `README.md` - Full documentation
- `INSTALLATION.md` - Setup guide
- `setup.py` - Package installer
- `authshield.service` - Systemd service file
- `requirements.txt` - Dependencies
- `.gitignore` - Git ignore rules
- `test_auth.log` - Example log (for testing)

❌ **Excluded** (by .gitignore):
- `config.json` - Sensitive credentials
- `logs/` - Runtime logs
- `__pycache__/` - Python cache
- Virtual environments

---

## Optional: Create GitHub Pages Documentation

Add a `docs/` folder with additional guides at:
`https://github.com/USERNAME/authshield/wiki`

---

## Future Updates

To push updates after making changes:

```bash
git add .
git commit -m "Update: description of changes"
git push origin main
```

---

## Share with Others

Your repository URL:
```
https://github.com/USERNAME/authshield
```

Others can install with:
```bash
git clone https://github.com/USERNAME/authshield.git
cd authshield
pip install -r requirements.txt
python authshield.py config.json
```
