from django.contrib import admin
from .models import Conversation, Message


class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    readonly_fields = ('created_at',)


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'participant1',
        'participant2',
        'created_at',
        'updated_at',
    )

    search_fields = (
        'participant1__username',
        'participant2__username',
    )

    inlines = [MessageInline]


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'conversation',
        'sender',
        'content',
        'is_read',
        'created_at',
    )

    list_filter = ('is_read', 'created_at')

    search_fields = (
        'sender__username',
        'content',
    )

    readonly_fields = ('created_at',)