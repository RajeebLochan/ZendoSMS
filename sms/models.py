from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class SMSLog(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('sent', 'Sent'),
        ('failed', 'Failed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sms_logs')
    phone = models.CharField(max_length=15)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    is_test = models.BooleanField(default=False)
    response_data = models.JSONField(blank=True, null=True)
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.phone} - {self.status}"

    class Meta:
        ordering = ['-sent_at']


class TestSMSLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='test_sms_logs')
    sent_date = models.DateField(auto_now_add=True)
    count = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.user.username} - {self.sent_date} - {self.count}"

    class Meta:
        unique_together = ['user', 'sent_date']
