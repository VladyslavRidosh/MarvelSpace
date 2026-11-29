from django.contrib import admin
from .models import Mission, MissionProgress, ActiveDay


@admin.register(Mission)
class MissionAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'rank',
        'mission_type',
        'target',
        'xp_reward',
        'is_required',
        'order',
    )

    list_filter = (
        'rank',
        'mission_type',
        'is_required',
    )

    search_fields = (
        'title',
        'description',
    )

    ordering = ('rank', 'order')


@admin.register(MissionProgress)
class MissionProgressAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'mission',
        'current_progress',
        'is_completed',
        'completed_at',
    )

    list_filter = (
        'is_completed',
        'mission__rank',
    )

    search_fields = (
        'user__username',
        'mission__title',
    )

@admin.register(ActiveDay)
class ActiveDayAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'date',
    )

    list_filter = (
        'date',
    )

    search_fields = (
        'user__username',
    )

    ordering = ('-date',)