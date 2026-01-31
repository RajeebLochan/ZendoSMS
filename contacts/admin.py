from django.contrib import admin
from .models import Contact


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'user', 'created_at']
    list_filter = ['user', 'created_at']
    search_fields = ['name', 'phone', 'user__username']
    date_hierarchy = 'created_at'
