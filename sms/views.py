from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.conf import settings
from django.db.models import F
from subscriptions.models import UserSubscription
from contacts.models import Contact
from .models import SMSLog, TestSMSLog
from .utils import send_sms, send_bulk_sms, validate_phone_number


def _send_form_context(user):
    """Context needed to render the send form (contacts list, test SMS flag)."""
    today = timezone.now().date()
    test_log = TestSMSLog.objects.filter(user=user, sent_date=today).first()
    return {
        'contacts': Contact.objects.filter(user=user),
        'can_send_test': not test_log or test_log.count < settings.MAX_TEST_SMS_PER_DAY,
    }


@login_required
def send_sms_view(request):
    """Send single or bulk SMS."""
    if request.method == 'POST':
        message = request.POST.get('message')
        is_test = request.POST.get('is_test') == 'on'
        
        if not message:
            messages.error(request, 'Message is required.')
            return render(request, 'sms/send.html', _send_form_context(request.user))
        
        # Handle test SMS
        if is_test:
            phone = request.POST.get('phone')
            if not phone:
                messages.error(request, 'Phone number is required for test SMS.')
                return render(request, 'sms/send.html', _send_form_context(request.user))
            
            # Check if test SMS already sent today
            today = timezone.now().date()
            test_log = TestSMSLog.objects.filter(
                user=request.user,
                sent_date=today
            ).first()
            
            if test_log and test_log.count >= settings.MAX_TEST_SMS_PER_DAY:
                messages.error(
                    request,
                    f'You have already sent {settings.MAX_TEST_SMS_PER_DAY} test SMS today. '
                    'Test SMS limit: 1 per day.'
                )
                return render(request, 'sms/send.html', _send_form_context(request.user))
            
            # Send test SMS
            result = send_sms(request.user, phone, message, is_test=True)
            
            if result['success']:
                # Update or create test log
                if test_log:
                    test_log.count += 1
                    test_log.save()
                else:
                    TestSMSLog.objects.create(user=request.user)
                
                messages.success(request, 'Test SMS sent successfully!')
            else:
                messages.error(request, f'Failed to send test SMS: {result["message"]}')
            
            return redirect('sms:send')
        
        # Handle regular SMS (requires active subscription)
        # Get active subscription
        active_subscription = UserSubscription.objects.filter(
            user=request.user,
            is_active=True,
            end_date__gte=timezone.now()
        ).first()
        
        if not active_subscription or active_subscription.sms_remaining <= 0:
            messages.error(
                request,
                'No active subscription or insufficient SMS credits. Please buy a plan first.'
            )
            return redirect('subscriptions:plan_list')
        
        # Get phone numbers
        phone_numbers = []
        
        # Single phone number
        single_phone = request.POST.get('phone')
        if single_phone:
            phone_numbers.append(single_phone)
        
        # Bulk from contacts
        selected_contacts = [c for c in request.POST.getlist('contacts') if c.isdigit()]
        if selected_contacts:
            contacts = Contact.objects.filter(id__in=selected_contacts, user=request.user)
            phone_numbers.extend([c.phone for c in contacts])
        
        # Send only once to each number (the same number may be typed in and
        # also selected as a contact), so it is not charged twice.
        unique_numbers = []
        seen = set()
        for phone in phone_numbers:
            key = validate_phone_number(phone) or phone.strip()
            if key not in seen:
                seen.add(key)
                unique_numbers.append(phone)
        phone_numbers = unique_numbers
        
        if not phone_numbers:
            messages.error(request, 'Please provide at least one phone number.')
            return render(request, 'sms/send.html', _send_form_context(request.user))
        
        # Check if enough SMS credits
        if len(phone_numbers) > active_subscription.sms_remaining:
            messages.error(
                request,
                f'Insufficient SMS credits. You need {len(phone_numbers)} credits '
                f'but only have {active_subscription.sms_remaining} remaining.'
            )
            return render(request, 'sms/send.html', _send_form_context(request.user))
        
        # Send SMS
        result = send_bulk_sms(request.user, phone_numbers, message, is_test=False)
        
        # Deduct SMS credits atomically so concurrent sends don't overwrite
        # each other's deduction.
        UserSubscription.objects.filter(pk=active_subscription.pk).update(
            sms_remaining=F('sms_remaining') - result['success']
        )
        active_subscription.refresh_from_db(fields=['sms_remaining'])
        
        messages.success(
            request,
            f'SMS sent to {result["success"]} numbers. '
            f'{result["failed"]} failed. '
            f'Remaining credits: {active_subscription.sms_remaining}'
        )
        
        return redirect('sms:history')
    
    # GET request
    return render(request, 'sms/send.html', _send_form_context(request.user))


@login_required
def sms_history(request):
    """Display SMS sending history."""
    sms_logs = SMSLog.objects.filter(user=request.user)
    context = {
        'sms_logs': sms_logs,
        'sent_count': sms_logs.filter(status='sent').count(),
        'failed_count': sms_logs.filter(status='failed').count(),
        'test_count': sms_logs.filter(is_test=True).count(),
    }
    return render(request, 'sms/history.html', context)
