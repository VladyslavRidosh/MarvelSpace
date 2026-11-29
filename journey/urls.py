from django.urls import path

from . import views


urlpatterns = [
    path('', views.hero_journey, name='hero_journey'),
]