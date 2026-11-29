
from django.utils import timezone
from django.db import transaction
from django.db.models import Count, Max
from core.models import Notification
from .models import ActiveDay, Mission, MissionProgress

from accounts.models import Follow
from posts.models import Post, Like, Story, SavedPost


def record_activity(user):
    if not user.is_authenticated:
        return

    ActiveDay.objects.get_or_create(
        user=user,
        date=timezone.localdate()
    )


def get_mission_value(user, mission_type):

    if mission_type == Mission.MissionType.PROFILE:
        return int(bool(user.avatar and user.bio.strip()))

    if mission_type == Mission.MissionType.FOLLOW:
        return Follow.objects.filter(follower=user).count()

    if mission_type == Mission.MissionType.LIKES_GIVEN:
        return Like.objects.filter(
            user=user
        ).exclude(
            post__author=user
        ).count()

    if mission_type == Mission.MissionType.POSTS_CREATED:
        return Post.objects.filter(author=user).count()

    if mission_type == Mission.MissionType.LIKES_RECEIVED:
        return Like.objects.filter(post__author=user).count()

    if mission_type == Mission.MissionType.FOLLOWERS:
        return Follow.objects.filter(following=user).count()

    if mission_type == Mission.MissionType.ACTIVE_DAYS:
        return ActiveDay.objects.filter(user=user).count()

    if mission_type == Mission.MissionType.SAVED_POSTS:
        return SavedPost.objects.filter(user=user).count()

    if mission_type == Mission.MissionType.STORIES:
        return Story.objects.filter(author=user).count()

    if mission_type == Mission.MissionType.SINGLE_POST_LIKES:
        result = Like.objects.filter(
            post__author=user
        ).values('post').annotate(
            total=Count('id')
        ).aggregate(
            maximum=Max('total')
        )

        return result['maximum'] or 0

    return 0



def sync_mission_progress(user):

    missions = Mission.objects.all()

    for mission in missions:

        with transaction.atomic():

            progress, created = MissionProgress.objects.get_or_create(
                user=user,
                mission=mission
            )

            progress = MissionProgress.objects.select_for_update().get(
                pk=progress.pk
            )

            if progress.is_completed:
                continue

            current_value = get_mission_value(
                user,
                mission.mission_type
            )

            progress.current_progress = min(
                current_value,
                mission.target
            )

            can_receive_xp = (
                mission.rank == 'hero'
                or (
                    mission.rank == 'avenger'
                    and user.role in ['hero', 'avenger']
                )
                or (
                    mission.rank == 'legendary'
                    and user.role == 'avenger'
                )
            )

            if (
                progress.current_progress >= mission.target
                and can_receive_xp
            ):
                progress.is_completed = True
                progress.completed_at = timezone.now()

                user.xp += mission.xp_reward
                user.save(update_fields=['xp'])

            progress.save()

    if check_rank_promotion(user):
        sync_mission_progress(user)


def check_rank_promotion(user):

    if user.role == 'civilian':
        required_missions = Mission.objects.filter(
            rank=Mission.Rank.HERO,
            is_required=True
        )

        completed_count = MissionProgress.objects.filter(
            user=user,
            mission__in=required_missions,
            is_completed=True
        ).count()

        if (
            required_missions.exists()
            and completed_count == required_missions.count()
        ):
            user.role = 'hero'
            user.save(update_fields=['role'])

            Notification.objects.create(
                recipient=user,
                sender=user,
                notification_type='rank_up',
                rank='hero'
            )

            return True

    elif user.role == 'hero':
        required_missions = Mission.objects.filter(
            rank=Mission.Rank.AVENGER,
            is_required=True
        )

        completed_count = MissionProgress.objects.filter(
            user=user,
            mission__in=required_missions,
            is_completed=True
        ).count()

        if (
            required_missions.exists()
            and completed_count == required_missions.count()
        ):
            user.role = 'avenger'
            user.save(update_fields=['role'])

            Notification.objects.create(
                recipient=user,
                sender=user,
                notification_type='rank_up',
                rank='avenger'
            )

            return True

    return False
