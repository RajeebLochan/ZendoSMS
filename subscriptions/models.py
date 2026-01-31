from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class SubscriptionPlan(models.Model):
    name = models.CharField(max_length=50)
    price = models.FloatField()
    sms_limit = models.IntegerField()
    validity_days = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['price']


class UserSubscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subscriptions')
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)
    sms_remaining = models.IntegerField()
    start_date = models.DateTimeField(auto_now_add=True)
    end_date = models.DateTimeField()
    is_active = models.BooleanField(default=True)
    payment_id = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.plan.name}"

    def is_expired(self):
        return self.end_date < timezone.now()

    def deactivate_if_expired(self):
        if self.is_expired() and self.is_active:
            self.is_active = False
            self.save()
            return True
        return False

    class Meta:
        ordering = ['-start_date']
