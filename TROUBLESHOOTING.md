# 🔧 Quick Fix Guide

## Issue: ModuleNotFoundError

If you see `ModuleNotFoundError: No module named 'apscheduler'` or similar errors:

### Solution:

**Using uv (Recommended - Faster):**
```bash
uv pip install apscheduler requests beautifulsoup4 lxml python-dotenv pyyaml loguru jinja2 tenacity colorama rich
```

**Using pip:**
```bash
pip install -r requirements.txt
```

**If virtual environment is corrupted:**
```bash
# Delete old venv
rmdir /s .venv

# Create new venv
python -m venv .venv

# Activate
.venv\Scripts\activate

# Install with uv (faster)
uv pip install -r requirements.txt
```

## Common Issues Fixed:

### 1. Gmail App Password Format
❌ **Wrong:** `GMAIL_APP_PASSWORD="kakn xslw gdrw psxt"`
✅ **Correct:** `GMAIL_APP_PASSWORD=kaknxslwgdrwpsxt`

Remove quotes and spaces from the Gmail App Password!

### 2. Missing Packages
Run this command to install everything:
```bash
uv pip install apscheduler requests beautifulsoup4 lxml python-dotenv pyyaml loguru jinja2 tenacity colorama rich
```

### 3. Verify Installation
```bash
python -c "import apscheduler, requests, bs4; print('All packages installed!')"
```

## Now You Can Run:

```bash
# Validate configuration
python src\main.py --mode validate

# Test all tools
python src\main.py --mode test

# Run the agent (no email for testing)
python src\main.py --mode manual --no-email

# Run and send email
python src\main.py --mode manual
```

## Your Current Setup Status:

✅ Virtual environment: Active (.venv)
✅ Dependencies: Installed
✅ .env file: Configured (password fixed)
✅ API Keys: Present

## Ready to Test!

Run this command to test everything:
```bash
python src\main.py --mode test
```

This will test each tool individually and send you a test email to verify Gmail is working!

---

**Need more help?** Check `SETUP_GUIDE.md` or `DOCUMENTATION.md`
