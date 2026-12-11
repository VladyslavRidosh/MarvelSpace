from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search, name='search'),
    path('explore/', views.explore, name='explore'),
    path('saved/', views.saved_posts, name='saved_posts'),
    path('notifications/', views.notifications, name='notifications'),
    path('api/notifications/unread/',views.unread_notifications_api,name='unread_notifications_api'),
]