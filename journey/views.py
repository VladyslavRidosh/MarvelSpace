
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Mission, MissionProgress
from .services import sync_mission_progress


@login_required
def hero_journey(request):

    sync_mission_progress(request.user)

    missions = list(
        Mission.objects.all().order_by('order')
    )

    progress_records = MissionProgress.objects.filter(
        user=request.user
    )

    progress_by_mission = {
        progress.mission_id: progress
        for progress in progress_records
    }

    for mission in missions:

        progress = progress_by_mission.get(mission.id)

        mission.current_progress = (
            progress.current_progress if progress else 0
        )

        mission.is_completed = (
            progress.is_completed if progress else False
        )

        mission.progress_percent = min(
            int(
                mission.current_progress / mission.target * 100
            ),
            100
        )

        if mission.rank == 'hero':
            mission.is_locked = False

        elif mission.rank == 'avenger':
            mission.is_locked = request.user.role == 'civilian'

        elif mission.rank == 'legendary':
            mission.is_locked = request.user.role != 'avenger'

    hero_missions = [
        mission for mission in missions
        if mission.rank == 'hero'
    ]

    avenger_missions = [
        mission for mission in missions
        if mission.rank == 'avenger'
    ]

    legendary_missions = [
        mission for mission in missions
        if mission.rank == 'legendary'
    ]

    return render(
        request,
        'journey/hero_journey.html',
        {
            'hero_missions': hero_missions,
            'avenger_missions': avenger_missions,
            'legendary_missions': legendary_missions,
            'progress_by_mission': progress_by_mission,
        }
    )
