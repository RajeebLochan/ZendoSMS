import requests
from django.conf import settings
from .models import SMSLog
import re


def validate_phone_number(phone):
    """Validate Indian phone number format."""
    # Remove all non-numeric characters
    phone = re.sub(r'\D', '', phone)
    
    # Check if it's a valid 10-digit Indian number
    if len(phone) == 10 and phone.isdigit():
        return phone
    # Check if it has country code
    elif len(phone) == 12 and phone.startswith('91'):
        return phone[2:]
    elif len(phone) == 13 and phone.startswith('+91'):
        return phone[3:]
    
    return None


def send_sms(user, phone, message, is_test=False):
    """
    Send SMS using Fast2SMS API.
    
    Args:
        user: Django User object
        phone: Phone number (string)
        message: SMS message (string)
        is_test: Whether this is a test SMS (boolean)
    
    Returns:
        dict: Response with success status and message
    """
    # Validate phone number
    validated_phone = validate_phone_number(phone)
    if not validated_phone:
        # Log failed attempt
        SMSLog.objects.create(
            user=user,
            phone=phone,
            message=message,
            status='failed',
            is_test=is_test,
            response_data={'error': 'Invalid phone number'}
        )
        return {
            'success': False,
            'message': 'Invalid phone number format'
        }
    
    # Prepare API request
    url = "https://www.fast2sms.com/dev/bulkV2"
    payload = {
        "route": "q",
        "message": message,
        "language": "english",
        "numbers": validated_phone
    }
    headers = {
        "authorization": settings.FAST2SMS_API_KEY,
        "Content-Type": "application/json"
    }
    
    try:
        # Send SMS
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response_data = response.json()
        
        # Determine status
        if response.status_code == 200 and response_data.get('return'):
            status = 'sent'
            success = True
            msg = 'SMS sent successfully'
        else:
            status = 'failed'
            success = False
            msg = response_data.get('message', 'Failed to send SMS')
        
        # Log the SMS
        SMSLog.objects.create(
            user=user,
            phone=validated_phone,
            message=message,
            status=status,
            is_test=is_test,
            response_data=response_data
        )
        
        return {
            'success': success,
            'message': msg,
            'data': response_data
        }
    
    except requests.exceptions.RequestException as e:
        # Log failed attempt
        SMSLog.objects.create(
            user=user,
            phone=validated_phone,
            message=message,
            status='failed',
            is_test=is_test,
            response_data={'error': str(e)}
        )
        
        return {
            'success': False,
            'message': f'Network error: {str(e)}'
        }
    except Exception as e:
        # Log failed attempt
        SMSLog.objects.create(
            user=user,
            phone=validated_phone,
            message=message,
            status='failed',
            is_test=is_test,
            response_data={'error': str(e)}
        )
        
        return {
            'success': False,
            'message': f'Error: {str(e)}'
        }


def send_bulk_sms(user, phone_numbers, message, is_test=False):
    """
    Send SMS to multiple phone numbers.
    
    Args:
        user: Django User object
        phone_numbers: List of phone numbers
        message: SMS message (string)
        is_test: Whether this is a test SMS (boolean)
    
    Returns:
        dict: Response with success count and results
    """
    results = []
    success_count = 0
    failed_count = 0
    
    for phone in phone_numbers:
        result = send_sms(user, phone, message, is_test)
        results.append({
            'phone': phone,
            'success': result['success'],
            'message': result['message']
        })
        
        if result['success']:
            success_count += 1
        else:
            failed_count += 1
    
    return {
        'total': len(phone_numbers),
        'success': success_count,
        'failed': failed_count,
        'results': results
    }
