from django.urls import path
from . import views


urlpatterns = [
    path(
        '',
        views.inbox,
        name='inbox'
    ),
    path(
        'unread-api/',
        views.unread_messages_api,
        name='unread_messages_api'
    ),
    path(
        'start/<str:username>/',
        views.start_conversation,
        name='start_conversation'
    ),

    path(
        '<int:conversation_id>/',
        views.conversation_detail,
        name='conversation_detail'
    ),

    path(
        '<int:conversation_id>/send/',
        views.send_message,
        name='send_message'
    ),
  
]