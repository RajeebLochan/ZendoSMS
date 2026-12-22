# 🚀 Quick Start Guide

## Setup Instructions (5 minutes)

### 1. Install Dependencies (Already Done ✓)
```bash
pip install django requests
```

### 2. Database Setup (Already Done ✓)
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Sample Plans (Already Done ✓)
```bash
python manage.py create_plans
```

### 4. Create Admin User
```bash
python manage.py createsuperuser
```
- Username: admin
- Email: admin@example.com
- Password: admin123 (or your choice)

### 5. Configure Fast2SMS API Key (Important!)

Set it as an environment variable before starting the server:
```bash
export FAST2SMS_API_KEY='YOUR_ACTUAL_API_KEY_HERE'
```

Get your API key from: https://www.fast2sms.com/
- Sign up for free account
- Get API key from dashboard
- Set it in the `FAST2SMS_API_KEY` environment variable

### 6. Run Server
```bash
python manage.py runserver
```

### 7. Access the Application

- **Landing Page**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Signup**: http://127.0.0.1:8000/accounts/signup/
- **Login**: http://127.0.0.1:8000/accounts/login/

## 🎯 Quick Test Flow

1. **Sign Up**: Create a new user account
2. **Login**: Access dashboard
3. **Buy Plan**: Choose and purchase a plan (dummy payment)
4. **Add Contact**: Add a test contact with valid phone number
5. **Send Test SMS**: Send 1 free test SMS (no credit deduction)
6. **Send Regular SMS**: Send SMS using plan credits
7. **Import Contacts**: Try CSV/VCF import feature
8. **View History**: Check SMS sending history

## 📋 Sample CSV for Testing

Create `contacts.csv`:
```csv
name,phone,email
John Doe,9876543210,john@example.com
Jane Smith,9123456789,jane@example.com
Bob Wilson,9988776655,bob@example.com
```

## 🔑 Admin Panel Access

Login to admin panel to:
- View all users
- Manage subscription plans
- Monitor SMS logs
- Check user subscriptions

## ⚠️ Important Notes

1. **Fast2SMS API Key**: Required for actual SMS sending
2. **Test SMS**: Works without API key (simulated)
3. **Phone Format**: Use 10-digit Indian numbers (without +91)
4. **CSV Format**: First row must be headers
5. **Rate Limits**: 1 test SMS per day per user

## 🎨 Features to Test

✅ User Registration & Login
✅ Dashboard Statistics
✅ Buy Subscription Plans
✅ Add Contacts Manually
✅ Import from CSV
✅ Import from VCF
✅ Send Single SMS
✅ Send Bulk SMS
✅ Test SMS Feature
✅ SMS History
✅ Contact Management

## 🐛 Troubleshooting

**Port Already in Use**:
```bash
python manage.py runserver 8080
```

**Static Files Not Loading**:
```bash
python manage.py collectstatic
```

**Database Errors**:
```bash
python manage.py migrate --run-syncdb
```

## 📱 Test Phone Numbers

For testing without API key:
- Use any 10-digit number
- SMS will be logged but not sent
- Check SMS History to verify

## 🎁 Demo Credentials (After Creating)

- Username: demo
- Password: demo123
- Or use your own credentials

## 🚀 Production Deployment

See README.md for detailed production setup including:
- PostgreSQL configuration
- Static files setup
- Security settings
- Server configuration

## 📧 Need Help?

Check:
1. README.md - Full documentation
2. Code comments - Inline explanations
3. Django docs - https://docs.djangoproject.com/

---

**Your SMS SaaS Platform is Ready! 🎉**

Start testing and enjoy the features!
