from .models import Notification
from django.db.models import Q
from messaging.models import Message

def unread_notifications_count(request):

    if request.user.is_authenticated:
        count = Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).count()
    else:
        count = 0

    return {
        'unread_notifications_count': count
    }
def unread_messages_count(request):

    if not request.user.is_authenticated:
        return {
            'unread_messages_count': 0
        }

    count = Message.objects.filter(
        is_read=False
    ).exclude(
        sender=request.user
    ).filter(
        Q(conversation__participant1=request.user) |
        Q(conversation__participant2=request.user)
    ).count()

    return {
        'unread_messages_count': count
    }