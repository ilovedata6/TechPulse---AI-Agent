# 🚀 Quick Start Checklist

Follow this checklist to get TechPulse Agent running in 15 minutes!

## ✅ Step-by-Step Setup

### 1️⃣ Environment Setup (5 minutes)
- [ ] Open Command Prompt in project directory
- [ ] Run `setup.bat` to create virtual environment and install dependencies
- [ ] Wait for installation to complete

### 2️⃣ Get API Keys (5 minutes)

#### NewsAPI (Required)
- [ ] Visit: https://newsapi.org/register
- [ ] Sign up (free, no credit card)
- [ ] Copy your API key
- [ ] Paste into `.env` file

#### OpenWeatherMap (Required)
- [ ] Visit: https://home.openweathermap.org/users/sign_up
- [ ] Sign up (free, no credit card)
- [ ] Go to: https://home.openweathermap.org/api_keys
- [ ] Copy your API key
- [ ] Paste into `.env` file

#### Gmail App Password (Required)
- [ ] Go to: https://myaccount.google.com/security
- [ ] Enable 2-Step Verification if not already enabled
- [ ] Go to: https://myaccount.google.com/apppasswords
- [ ] Select app: Mail, Select device: Windows Computer
- [ ] Click "Generate"
- [ ] Copy the 16-character password (no spaces)
- [ ] Paste into `.env` file as GMAIL_APP_PASSWORD

#### ExchangeRate-API (Optional)
- [ ] Visit: https://www.exchangerate-api.com/
- [ ] Sign up for free (1,500 requests/month)
- [ ] Copy your API key
- [ ] Paste into `.env` file
- [ ] (Or skip - agent will use fallback rates)

### 3️⃣ Configure .env File (2 minutes)
- [ ] Open `.env` file in notepad
- [ ] Fill in all required fields:
  ```env
  GMAIL_USER=your.email@gmail.com
  GMAIL_APP_PASSWORD=your-16-char-password-here
  RECIPIENT_EMAIL=your.email@gmail.com
  NEWS_API_KEY=your-newsapi-key
  OPENWEATHER_API_KEY=your-openweather-key
  EXCHANGE_RATE_API_KEY=your-exchangerate-key (optional)
  ```
- [ ] Save and close

### 4️⃣ Validate Setup (1 minute)
```bash
python src\main.py --mode validate
```
- [ ] All checks should pass ✅
- [ ] If any fail, review error messages and fix

### 5️⃣ Test Tools (2 minutes)
```bash
python src\main.py --mode test
```
- [ ] Wait for all tools to be tested
- [ ] Check that most tools pass (some may fail due to API limits)
- [ ] Verify test email is received in your inbox

### 6️⃣ First Run (1 minute)
```bash
python src\main.py --mode manual --no-email
```
- [ ] Agent should run without errors
- [ ] Review the console output
- [ ] Check logs at `logs\techpulse.log`

### 7️⃣ Send First Email Report
```bash
python src\main.py --mode manual
```
- [ ] Wait for agent to complete
- [ ] Check your email inbox
- [ ] Open and review the HTML report
- [ ] Verify all sections are present

---

## 🎯 Quick Reference

### Daily Commands

```bash
# Run once and send email
python src\main.py --mode manual

# Run without email (testing)
python src\main.py --mode manual --no-email

# Schedule daily runs at 7 AM
python src\main.py --mode scheduled
```

### Troubleshooting Commands

```bash
# Validate configuration
python src\main.py --mode validate

# Test all tools
python src\main.py --mode test

# Check logs
type logs\techpulse.log
```

---

## 📋 Configuration Checklist

### Required API Keys
- ✅ NewsAPI Key
- ✅ OpenWeatherMap Key
- ✅ Gmail User
- ✅ Gmail App Password
- ✅ Recipient Email

### Optional API Keys
- ⚪ ExchangeRate-API Key (will use fallback)
- ⚪ GitHub Token (will use public API)
- ⚪ OpenAI Key (for future features)

---

## 🎉 Success Indicators

You'll know everything is working when:

- ✅ Validation passes without errors
- ✅ Test email arrives in your inbox
- ✅ Manual run completes successfully
- ✅ HTML email report looks beautiful
- ✅ All sections have data
- ✅ No errors in logs

---

## 🆘 Common Issues

### "Module not found"
```bash
pip install -r requirements.txt
```

### "Authentication failed" (Email)
- Use App Password, not regular password
- Ensure 2FA is enabled
- No spaces in password
- Correct email format

### "API Key invalid"
- Double-check you copied the full key
- No extra spaces before/after
- Key is activated (check provider dashboard)
- Not exceeded free tier limits

### "No data returned"
- Check internet connection
- Verify API keys are valid
- Some free APIs have low limits
- Try again in a few hours

---

## 🎓 Next Steps

Once everything is working:

1. **Customize Settings**
   - Edit `config/settings.yaml`
   - Choose your preferred sections
   - Set your delivery time
   - Filter news topics

2. **Schedule Daily Runs**
   ```bash
   python src\main.py --mode scheduled
   ```

3. **Setup Windows Task Scheduler** (Production)
   - More reliable than keeping terminal open
   - Runs even if you restart computer
   - See SETUP_GUIDE.md for instructions

4. **Explore Features**
   - Review different report sections
   - Check learning resources
   - Monitor job opportunities
   - Track currency rates

---

## 📞 Need Help?

1. **Check Logs**: `type logs\techpulse.log`
2. **Read Docs**: Open `SETUP_GUIDE.md` or `DOCUMENTATION.md`
3. **Test Tools**: `python src\main.py --mode test`
4. **Validate Config**: `python src\main.py --mode validate`

---

## ✨ Enjoy Your Daily Tech Intelligence!

Every morning, you'll receive a comprehensive briefing with:
- 🗞️ Latest AI/ML news
- 🌤️ Lahore weather & AQI
- 💱 Currency rates
- 💼 Job opportunities
- 📚 Learning resources

**All in one beautiful email!** ✉️

---

Made with ❤️ for AI Engineers | Lahore, Pakistan 🇵🇰
