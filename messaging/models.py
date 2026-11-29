from django.db import models
from django.conf import settings
from django.db.models import Q, F


class Conversation(models.Model):

    participant1 = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='conversations_as_first'
    )

    participant2 = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='conversations_as_second'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

        constraints = [
            models.UniqueConstraint(
                fields=['participant1', 'participant2'],
                name='unique_conversation'
            ),
            models.CheckConstraint(
                condition=Q(participant1__lt=F('participant2')),
                name='different_conversation_participants'
            ),
        ]

    def __str__(self):
        return f'{self.participant1} — {self.participant2}'


class Message(models.Model):

    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name='messages'
    )

    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='sent_messages'
    )

    content = models.TextField(max_length=2000)

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'{self.sender}: {self.content[:30]}'