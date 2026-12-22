# 📩 Mini SaaS: Bulk SMS Platform

A full-featured SaaS platform for sending bulk SMS messages built with Django, Bootstrap 5, and Fast2SMS API.

## 🚀 Features

### Core Features
- ✅ User Authentication (Signup/Login/Logout)
- ✅ Landing Page with Pricing
- ✅ Dashboard with Statistics
- ✅ Subscription Plans (Basic/Pro/Enterprise)
- ✅ Send Single SMS
- ✅ Send Bulk SMS
- ✅ Test SMS (1 free per day)
- ✅ Contact Management
- ✅ Import Contacts (CSV/VCF)
- ✅ SMS History & Tracking
- ✅ Beautiful Bootstrap 5 UI

### Tech Stack
- **Backend**: Django 5.2+
- **Frontend**: HTML, CSS, Bootstrap 5, Bootstrap Icons
- **Database**: SQLite (Development) / PostgreSQL (Production-ready)
- **SMS API**: Fast2SMS
- **Authentication**: Django Auth System

## 📋 Installation & Setup

### Prerequisites
- Python 3.8+
- pip

### Step 1: Install Dependencies
```bash
pip install django requests
```

### Step 2: Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### Step 4: Create Sample Subscription Plans
```bash
python manage.py shell
```

Then run:
```python
from subscriptions.models import SubscriptionPlan

# Basic Plan
SubscriptionPlan.objects.create(
    name="Basic",
    price=99,
    sms_limit=100,
    validity_days=30,
    description="Perfect for small businesses"
)

# Pro Plan
SubscriptionPlan.objects.create(
    name="Pro",
    price=299,
    sms_limit=500,
    validity_days=30,
    description="Most popular for growing businesses"
)

# Enterprise Plan
SubscriptionPlan.objects.create(
    name="Enterprise",
    price=999,
    sms_limit=2000,
    validity_days=30,
    description="For large-scale operations"
)

exit()
```

### Step 5: Configure Fast2SMS API Key

Set it as an environment variable (do not put the real key in `settings.py`):
```bash
export FAST2SMS_API_KEY='YOUR_ACTUAL_API_KEY_HERE'
```

Get your API key from: https://www.fast2sms.com/

### Step 6: Run Development Server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

## 📁 Project Structure

```
sms_saas/
├── accounts/              # User authentication
├── dashboard/             # Main dashboard
├── contacts/              # Contact management
├── subscriptions/         # Subscription plans
├── sms/                   # SMS sending & history
├── templates/             # HTML templates
├── static/                # CSS, JS, Images
├── media/                 # User uploads
├── sms_saas/              # Project settings
└── manage.py
```

## 🎯 User Flow

1. **Landing Page** → View pricing & features
2. **Signup/Login** → Create account
3. **Dashboard** → View stats & quick actions
4. **Buy Subscription** → Choose & purchase plan
5. **Add Contacts** → Manual or import (CSV/VCF)
6. **Send SMS** → Single or bulk messaging
7. **View History** → Track sent messages

## 📝 Key Models

### SubscriptionPlan
- name, price, sms_limit, validity_days

### UserSubscription
- user, plan, sms_remaining, start_date, end_date, is_active

### Contact
- user, name, phone, email

### SMSLog
- user, phone, message, status, is_test, sent_at

### TestSMSLog
- user, sent_date, count

## 🔐 Security Features

- ✅ Login required for all sensitive operations
- ✅ User can only access their own data
- ✅ CSRF protection enabled
- ✅ Phone number validation
- ✅ Test SMS rate limiting (1 per day)
- ✅ Subscription validation before sending

## 📤 CSV Import Format

```csv
name,phone,email
John Doe,9876543210,john@example.com
Jane Smith,9123456789,jane@example.com
```

## 📱 VCF Import Support

The platform supports standard vCard (VCF) format:
- Extracts FN (Full Name) field
- Extracts TEL (Telephone) field
- Supports multiple contacts in one file

## 🎨 UI Features

- Responsive Bootstrap 5 design
- Bootstrap Icons for visual appeal
- Smooth animations & transitions
- Clean, modern interface
- Mobile-friendly

## 🚀 Deployment (Production)

### For PostgreSQL:

1. Install psycopg2:
```bash
pip install psycopg2-binary
```

2. Update `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

3. Collect static files:
```bash
python manage.py collectstatic
```

4. Set the environment variables `DJANGO_DEBUG=False`, `DJANGO_SECRET_KEY=<a long random value>`
5. Set `DJANGO_ALLOWED_HOSTS` (comma-separated, e.g. `example.com,www.example.com`)
6. Use a production server (Gunicorn, uWSGI)

## 🔧 Admin Panel

Access at: http://127.0.0.1:8000/admin/

Features:
- Manage users
- Create/Edit subscription plans
- View all SMS logs
- Monitor user subscriptions

## 📊 Fast2SMS Integration

The platform uses Fast2SMS API for SMS delivery:
- Route: Quick transactional messages
- Language: English
- Format: JSON API
- Error handling included

## 🎁 Test SMS Feature

- Free test SMS: 1 per day per user
- No credit deduction
- Perfect for testing before bulk sending
- Tracked separately in database

## 🐛 Troubleshooting

### Issue: SMS not sending
- Check Fast2SMS API key in settings.py
- Verify API key has credits
- Check phone number format (10 digits)

### Issue: Import not working
- Verify CSV format (name,phone,email headers)
- Check file encoding (UTF-8)
- Ensure no special characters in phone numbers

## 📄 License

This project is open-source and available for educational purposes.

## 👨‍💻 Developer Notes

- Built with Django best practices
- Clean, modular code structure
- Comprehensive error handling
- User-friendly messages
- Ready for production deployment

## 🎯 Future Enhancements (Optional)

- Razorpay payment integration
- SMS templates
- Scheduled SMS
- Analytics dashboard
- WhatsApp integration
- Email notifications
- API for third-party integration

## 📧 Support

For issues or questions, check the code comments or Django documentation.

---

**Powered by Django & Fast2SMS** 🚀
