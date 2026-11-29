
from django.db import models
from django.conf import settings


class Mission(models.Model):

    class Rank(models.TextChoices):
        HERO = 'hero', 'Hero'
        AVENGER = 'avenger', 'Avenger'
        LEGENDARY = 'legendary', 'Legendary'

    class MissionType(models.TextChoices):
        PROFILE = 'profile', 'Complete Profile'
        FOLLOW = 'follow', 'Follow Users'
        LIKES_GIVEN = 'likes_given', 'Give Likes'
        POSTS_CREATED = 'posts_created', 'Create Posts'
        LIKES_RECEIVED = 'likes_received', 'Receive Likes'
        FOLLOWERS = 'followers', 'Gain Followers'
        ACTIVE_DAYS = 'active_days', 'Active Days'
        SAVED_POSTS = 'saved_posts', 'Save Posts'
        STORIES = 'stories', 'Publish Stories'
        SINGLE_POST_LIKES = 'single_post_likes', 'Likes on One Post'

    title = models.CharField(max_length=100)
    description = models.CharField(max_length=255)

    rank = models.CharField(
        max_length=15,
        choices=Rank.choices
    )

    mission_type = models.CharField(
        max_length=30,
        choices=MissionType.choices
    )

    target = models.PositiveIntegerField(default=1)
    xp_reward = models.PositiveIntegerField(default=0)
    is_required = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['rank', 'order']

    def __str__(self):
        return self.title


class MissionProgress(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='mission_progress'
    )

    mission = models.ForeignKey(
        Mission,
        on_delete=models.CASCADE,
        related_name='user_progress'
    )

    current_progress = models.PositiveIntegerField(default=0)
    is_completed = models.BooleanField(default=False)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ['mission__order']

        constraints = [
            models.UniqueConstraint(
                fields=['user', 'mission'],
                name='unique_user_mission_progress'
            )
        ]

    def __str__(self):
        return f'{self.user.username} - {self.mission.title}'
class ActiveDay(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='active_days'
    )

    date = models.DateField()

    class Meta:
        ordering = ['-date']

        constraints = [
            models.UniqueConstraint(
                fields=['user', 'date'],
                name='unique_user_active_day'
            )
        ]

    def __str__(self):
        return f'{self.user.username} - {self.date}'
