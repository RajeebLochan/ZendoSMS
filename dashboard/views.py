from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.utils import timezone
from subscriptions.models import UserSubscription
from sms.models import SMSLog, TestSMSLog
from contacts.models import Contact


@login_required
def dashboard_home(request):
    """Main dashboard view."""
    # Get active subscription
    active_subscription = UserSubscription.objects.filter(
        user=request.user,
        is_active=True,
        end_date__gte=timezone.now()
    ).first()
    
    # Check and deactivate expired subscriptions
    if active_subscription:
        active_subscription.deactivate_if_expired()
        if not active_subscription.is_active:
            active_subscription = None
    
    # Get statistics
    total_sms_sent = SMSLog.objects.filter(user=request.user, status='sent').count()
    total_contacts = Contact.objects.filter(user=request.user).count()
    
    # Check if test SMS sent today
    today = timezone.now().date()
    test_sms_today = TestSMSLog.objects.filter(
        user=request.user,
        sent_date=today
    ).first()
    
    can_send_test = (
        test_sms_today is None
        or test_sms_today.count < settings.MAX_TEST_SMS_PER_DAY
    )
    
    context = {
        'active_subscription': active_subscription,
        'total_sms_sent': total_sms_sent,
        'total_contacts': total_contacts,
        'can_send_test': can_send_test,
    }
    
    return render(request, 'dashboard/home.html', context)
