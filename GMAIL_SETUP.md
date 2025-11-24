# 📧 Gmail Setup Guide for TechPulse Agent

## Problem: Gmail Connection Failed

If you're getting errors like:
- "Connection unexpectedly closed"
- "Authentication failed"
- "WinError 10054"

Follow this guide to fix it!

---

## ✅ Step-by-Step Gmail Setup

### Step 1: Enable 2-Factor Authentication (2FA)

1. Go to: https://myaccount.google.com/security
2. Find "2-Step Verification"
3. Click "Get Started" if not already enabled
4. Follow the prompts to set up 2FA (SMS or Authenticator app)

### Step 2: Generate App Password

1. Go to: https://myaccount.google.com/apppasswords
   - **Note**: You MUST have 2FA enabled first!
2. You might see "App passwords" section
3. If asked:
   - Select app: **Mail**
   - Select device: **Windows Computer**
4. Click "Generate"
5. Copy the **16-character password** (it will look like: `abcd efgh ijkl mnop`)

### Step 3: Update .env File

Open your `.env` file and update:

```env
GMAIL_USER=ibilalsaeed6@gmail.com
GMAIL_APP_PASSWORD=abcdefghijklmnop
RECIPIENT_EMAIL=bazz455.bs@gmail.com
```

**Important Notes:**
- ❌ DON'T use quotes: `"abcd efgh ijkl mnop"`
- ❌ DON'T include spaces: `abcd efgh ijkl mnop`
- ✅ DO remove all spaces: `abcdefghijklmnop`
- ✅ DO use lowercase: `abcdefghijklmnop`

### Step 4: Current App Password Issue

Your current `.env` has:
```env
GMAIL_APP_PASSWORD=kaknxslwgdrwpsxt
```

This looks correct (no spaces, no quotes), but the connection is still failing. This could mean:

1. **Wrong password** - The App Password might be incorrect
2. **Password revoked** - You might have deleted the App Password from Google
3. **Network issue** - Your ISP or firewall might be blocking Gmail SMTP

### Step 5: Troubleshoot

#### Option A: Generate Fresh App Password (Recommended)

1. Go to: https://myaccount.google.com/apppasswords
2. Delete the old App Password
3. Generate a NEW one
4. Copy it carefully (all 16 characters, no spaces)
5. Update `.env` file
6. Run test again

#### Option B: Check Network/Firewall

If you're on a corporate network or using VPN:
- Try disabling VPN temporarily
- Check if port 587 is blocked
- Try using mobile hotspot to test

#### Option C: Use Alternative Email Method (Gmail Alternative)

If Gmail keeps failing, we can modify the code to use:
- Outlook/Hotmail SMTP
- SendGrid (free tier)
- Mailgun (free tier)

---

## 🧪 Test Gmail Connection

After updating `.env`, test with:

```bash
python -c "import smtplib; s = smtplib.SMTP('smtp.gmail.com', 587, timeout=30); s.starttls(); s.login('ibilalsaeed6@gmail.com', 'kaknxslwgdrwpsxt'); print('✅ Gmail works!'); s.quit()"
```

Replace with your actual credentials.

---

## 🔍 Common Errors & Solutions

### Error: "Authentication failed"
**Solution**: Generate a new App Password

### Error: "Connection closed by remote host"
**Possible causes**:
1. Wrong App Password
2. 2FA not enabled
3. Network/firewall blocking port 587
4. Too many failed attempts (wait 15 minutes)
5. Google blocked the login attempt

**Solution**: 
- Check Google security: https://myaccount.google.com/notifications
- Look for blocked sign-in attempts
- Allow the device if blocked

### Error: "SMTPAuthenticationError"
**Solution**: 
1. Regenerate App Password
2. Make sure you're using App Password, not regular password
3. Check username is correct (full email)

---

## 🚨 If Nothing Works

### Alternative: Use Outlook/Hotmail

1. Create a free Outlook.com account
2. No App Password needed!
3. Update `.env`:

```env
GMAIL_USER=youremail@outlook.com
GMAIL_APP_PASSWORD=your-regular-password
RECIPIENT_EMAIL=ibilalsaeed6@gmail.com
```

4. Update `src/tools/email_sender.py`:

```python
self.smtp_server = "smtp-mail.outlook.com"
self.smtp_port = 587
```

### Alternative: Use SendGrid (Most Reliable)

SendGrid offers 100 free emails/day:

1. Sign up: https://sendgrid.com/
2. Get API key
3. Much more reliable than Gmail!

---

## 📝 Quick Checklist

- [ ] 2FA enabled on Google account
- [ ] App Password generated (not regular password)
- [ ] App Password copied correctly (no spaces, no quotes)
- [ ] `.env` file updated
- [ ] `.env` file saved
- [ ] Not on VPN/blocked network
- [ ] Port 587 not blocked by firewall
- [ ] No pending security alerts in Google account

---

## 🎯 Next Steps

1. Generate a **fresh** App Password
2. Update `.env` with the new password
3. Run: `python src\main.py --mode test`
4. Check for the test email in your inbox

---

## 💡 Pro Tip

If you continue having Gmail issues, it might be easier to:
1. Use a SendGrid free account (100 emails/day)
2. Or use Outlook.com (more reliable SMTP)
3. Gmail SMTP can be finicky with App Passwords

---

**Need more help?** Let me know and I can:
- Help set up SendGrid
- Switch to Outlook SMTP
- Debug the specific error you're seeing

Made with ❤️ for TechPulse Agent
