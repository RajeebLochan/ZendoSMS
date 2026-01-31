from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import SubscriptionPlan, UserSubscription


@login_required
def plan_list(request):
    """Display all available subscription plans."""
    plans = SubscriptionPlan.objects.filter(is_active=True)
    return render(request, 'subscriptions/plan_list.html', {'plans': plans})


@login_required
def buy_plan(request, plan_id):
    """Purchase a subscription plan (dummy payment)."""
    plan = get_object_or_404(SubscriptionPlan, id=plan_id, is_active=True)
    
    if request.method == 'POST':
        # Deactivate any existing active subscriptions
        UserSubscription.objects.filter(
            user=request.user,
            is_active=True
        ).update(is_active=False)
        
        # Create new subscription
        end_date = timezone.now() + timedelta(days=plan.validity_days)
        subscription = UserSubscription.objects.create(
            user=request.user,
            plan=plan,
            sms_remaining=plan.sms_limit,
            end_date=end_date,
            payment_id=f'DUMMY_{timezone.now().timestamp()}'
        )
        
        messages.success(
            request,
            f'Successfully subscribed to {plan.name} plan! '
            f'You have {plan.sms_limit} SMS credits.'
        )
        return redirect('dashboard:home')
    
    return render(request, 'subscriptions/buy_plan.html', {'plan': plan})


@login_required
def subscription_history(request):
    """Display user's subscription history."""
    subscriptions = UserSubscription.objects.filter(user=request.user)
    return render(request, 'subscriptions/history.html', {'subscriptions': subscriptions})
