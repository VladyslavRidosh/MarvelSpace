from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.db.models import Q
from django.shortcuts import render
from django.views.decorators.http import require_POST
from django.utils import timezone
from django.http import JsonResponse
from .models import Conversation, Message

User = get_user_model()

@login_required
def inbox(request):

    conversations = Conversation.objects.filter(
        Q(participant1=request.user) |
        Q(participant2=request.user)
    ).prefetch_related(
        'messages',
        'participant1',
        'participant2'
    )

    conversation_data = []

    for conversation in conversations:

        if conversation.participant1 == request.user:
            other_user = conversation.participant2
        else:
            other_user = conversation.participant1

        last_message = conversation.messages.last()

        unread_count = conversation.messages.filter(
            is_read=False
        ).exclude(
            sender=request.user
        ).count()

        conversation_data.append({
            'conversation': conversation,
            'other_user': other_user,
            'last_message': last_message,
            'unread_count': unread_count,
        })

    return render(
        request,
        'messaging/inbox.html',
        {
            'conversation_data': conversation_data,
        }
    )
@login_required
def start_conversation(request, username):

    other_user = get_object_or_404(
        User,
        username=username
    )

    if other_user == request.user:
        return redirect('profile', username=username)

    participant1, participant2 = sorted(
        [request.user, other_user],
        key=lambda user: user.pk
    )

    conversation, created = Conversation.objects.get_or_create(
        participant1=participant1,
        participant2=participant2
    )

    return redirect(
        'conversation_detail',
        conversation_id=conversation.id
    )
@login_required
def conversation_detail(request, conversation_id):

    conversation = get_object_or_404(
        Conversation.objects.filter(
            Q(participant1=request.user) |
            Q(participant2=request.user)
        ),
        id=conversation_id
    )

    if conversation.participant1 == request.user:
        other_user = conversation.participant2
    else:
        other_user = conversation.participant1

    conversation.messages.filter(
        is_read=False
    ).exclude(
        sender=request.user
    ).update(
        is_read=True
    )

    messages = conversation.messages.select_related(
        'sender'
    ).all()

    return render(
        request,
        'messaging/conversation.html',
        {
            'conversation': conversation,
            'other_user': other_user,
            'messages': messages,
        }
    )
@login_required
@require_POST
def send_message(request, conversation_id):

    conversation = get_object_or_404(
        Conversation.objects.filter(
            Q(participant1=request.user) |
            Q(participant2=request.user)
        ),
        id=conversation_id
    )

    content = request.POST.get('content', '').strip()

    if content:
        Message.objects.create(
            conversation=conversation,
            sender=request.user,
            content=content
        )

        conversation.updated_at = timezone.now()
        conversation.save(update_fields=['updated_at'])

    return redirect(
        'conversation_detail',
        conversation_id=conversation.id
    )
@login_required
def unread_messages_api(request):

    unread_count = Message.objects.filter(
        is_read=False
    ).exclude(
        sender=request.user
    ).filter(
        Q(conversation__participant1=request.user) |
        Q(conversation__participant2=request.user)
    ).count()

    return JsonResponse({
        'unread_count': unread_count
    })