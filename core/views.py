from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth import get_user_model

from posts.models import Post, Story , SavedPost
from django.contrib.auth.decorators import login_required
from .models import Notification
from journey.services import record_activity, sync_mission_progress
User = get_user_model()



def home(request):
    posts = Post.objects.select_related(
        'author'
    ).prefetch_related(
        'media',
        'likes',
        'comments__author'
    ).all()

    stories = Story.objects.select_related(
        'author'
    ).order_by('-created_at')

    saved_post_ids = set()

    if request.user.is_authenticated:
        record_activity(request.user)
        sync_mission_progress(request.user)
        saved_post_ids = set(
            SavedPost.objects.filter(
                user=request.user
            ).values_list('post_id', flat=True)
        )

    return render(
        request,
        'core/home.html',
        {
            'posts': posts,
            'stories': stories,
            'saved_post_ids': saved_post_ids
        }
    )



def search(request):
    query = request.GET.get('q', '').strip()

    users = User.objects.none()

    if query:
        users = User.objects.filter(
            username__icontains=query,
            is_active=True
        ).order_by('username')[:30]

    return render(
        request,
        'core/search.html',
        {
            'query': query,
            'users': users,
        }
    )


def explore(request):
    posts = Post.objects.filter(
        media__media_type='image'
    ).select_related(
        'author'
    ).prefetch_related(
        'media'
    ).distinct()

    return render(
        request,
        'core/explore.html',
        {
            'posts': posts
        }
    )
@login_required
def saved_posts(request):
    saved_posts = SavedPost.objects.filter(
        user=request.user
    ).select_related(
        'post',
        'post__author'
    ).prefetch_related(
        'post__media',
        'post__likes'
    )

    return render(
        request,
        'core/saved_posts.html',
        {
            'saved_posts': saved_posts
        }
    )
@login_required
def notifications(request):
    Notification.objects.filter(
        recipient=request.user,
        is_read=False
    ).update(is_read=True)

    user_notifications = Notification.objects.filter(
        recipient=request.user
    ).select_related(
        'sender',
        'post',
        'post__author'
    )

    return render(
        request,
        'core/notifications.html',
        {
            'notifications': user_notifications
        }
    )
@login_required
def unread_notifications_api(request):
    count = Notification.objects.filter(
        recipient=request.user,
        is_read=False
    ).count()

    return JsonResponse({
        'unread_count': count
    })
