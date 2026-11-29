from django.core.management.base import BaseCommand

from journey.models import Mission


class Command(BaseCommand):
    help = 'Create default Hero Journey missions'

    def handle(self, *args, **options):

        missions = [
            # CIVILIAN -> HERO

            {
                'title': 'Complete Your Profile',
                'description': 'Add an avatar and write a bio.',
                'rank': 'hero',
                'mission_type': 'profile',
                'target': 1,
                'xp_reward': 50,
                'is_required': True,
                'order': 1,
            },
            {
                'title': 'Build Your Network',
                'description': 'Follow 5 users.',
                'rank': 'hero',
                'mission_type': 'follow',
                'target': 5,
                'xp_reward': 50,
                'is_required': True,
                'order': 2,
            },
            {
                'title': 'First Steps',
                'description': 'Give 25 valid likes to other users.',
                'rank': 'hero',
                'mission_type': 'likes_given',
                'target': 25,
                'xp_reward': 25,
                'is_required': True,
                'order': 3,
            },
            {
                'title': 'Active Fan',
                'description': 'Give 50 valid likes to other users.',
                'rank': 'hero',
                'mission_type': 'likes_given',
                'target': 50,
                'xp_reward': 50,
                'is_required': True,
                'order': 4,
            },
            {
                'title': 'Hero Supporter',
                'description': 'Give 100 valid likes to other users.',
                'rank': 'hero',
                'mission_type': 'likes_given',
                'target': 100,
                'xp_reward': 100,
                'is_required': True,
                'order': 5,
            },

            # HERO -> AVENGER

            {
                'title': 'Your First Collection',
                'description': 'Publish 5 posts.',
                'rank': 'avenger',
                'mission_type': 'posts_created',
                'target': 5,
                'xp_reward': 100,
                'is_required': True,
                'order': 1,
            },
            {
                'title': 'Community Recognition',
                'description': 'Receive 250 likes on your posts.',
                'rank': 'avenger',
                'mission_type': 'likes_received',
                'target': 250,
                'xp_reward': 150,
                'is_required': True,
                'order': 2,
            },
            {
                'title': 'Growing Community',
                'description': 'Gain 25 followers.',
                'rank': 'avenger',
                'mission_type': 'followers',
                'target': 25,
                'xp_reward': 100,
                'is_required': True,
                'order': 3,
            },
            {
                'title': 'Consistency',
                'description': 'Be active on 14 different days.',
                'rank': 'avenger',
                'mission_type': 'active_days',
                'target': 14,
                'xp_reward': 150,
                'is_required': True,
                'order': 4,
            },

            # OPTIONAL HERO MISSIONS

            {
                'title': 'Collector',
                'description': 'Save 10 posts.',
                'rank': 'avenger',
                'mission_type': 'saved_posts',
                'target': 10,
                'xp_reward': 50,
                'is_required': False,
                'order': 5,
            },
            {
                'title': 'Storyteller',
                'description': 'Publish 5 stories.',
                'rank': 'avenger',
                'mission_type': 'stories',
                'target': 5,
                'xp_reward': 75,
                'is_required': False,
                'order': 6,
            },
            {
                'title': 'Viral Moment',
                'description': 'Receive 50 likes on one post.',
                'rank': 'avenger',
                'mission_type': 'single_post_likes',
                'target': 50,
                'xp_reward': 75,
                'is_required': False,
                'order': 7,
            },
            {
                'title': 'Social Butterfly',
                'description': 'Follow 20 users.',
                'rank': 'avenger',
                'mission_type': 'follow',
                'target': 20,
                'xp_reward': 50,
                'is_required': False,
                'order': 8,
            },

            # AVENGER ACHIEVEMENTS

            {
                'title': 'Legendary Popularity',
                'description': 'Receive 1000 likes on your posts.',
                'rank': 'legendary',
                'mission_type': 'likes_received',
                'target': 1000,
                'xp_reward': 300,
                'is_required': False,
                'order': 1,
            },
            {
                'title': 'Legendary Community',
                'description': 'Gain 100 followers.',
                'rank': 'legendary',
                'mission_type': 'followers',
                'target': 100,
                'xp_reward': 250,
                'is_required': False,
                'order': 2,
            },
            {
                'title': 'Master Storyteller',
                'description': 'Publish 30 stories.',
                'rank': 'legendary',
                'mission_type': 'stories',
                'target': 30,
                'xp_reward': 200,
                'is_required': False,
                'order': 3,
            },
            {
                'title': 'Content Creator',
                'description': 'Publish 25 posts.',
                'rank': 'legendary',
                'mission_type': 'posts_created',
                'target': 25,
                'xp_reward': 250,
                'is_required': False,
                'order': 4,
            },
            {
                'title': 'True Dedication',
                'description': 'Be active on 60 different days.',
                'rank': 'legendary',
                'mission_type': 'active_days',
                'target': 60,
                'xp_reward': 300,
                'is_required': False,
                'order': 5,
            },
        ]

        created_count = 0

        for mission_data in missions:
            mission, created = Mission.objects.update_or_create(
                title=mission_data['title'],
                defaults=mission_data
            )

            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Missions processed: {len(missions)}. '
                f'New missions created: {created_count}.'
            )
        )