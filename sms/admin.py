from django.contrib import admin
from .models import SMSLog, TestSMSLog


@admin.register(SMSLog)
class SMSLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'status', 'is_test', 'sent_at']
    list_filter = ['status', 'is_test', 'sent_at']
    search_fields = ['user__username', 'phone', 'message']
    date_hierarchy = 'sent_at'
    readonly_fields = ['sent_at']


@admin.register(TestSMSLog)
class TestSMSLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'sent_date', 'count']
    list_filter = ['sent_date']
    search_fields = ['user__username']
