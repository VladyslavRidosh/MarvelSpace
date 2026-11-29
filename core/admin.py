from django.contrib import admin
from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):

    list_display = (
        'sender',
        'recipient',
        'notification_type',
        'post',
        'is_read',
        'created_at',
    )

    list_filter = (
        'notification_type',
        'is_read',
        'created_at',
    )

    search_fields = (
        'sender__username',
        'recipient__username',
    )

    ordering = ('-created_at',)