from dataclasses import asdict
from asgiref.sync import sync_to_async
from django.http import JsonResponse
from django.views import View

from workout.models import Routine, RoutineDTO


class Routines(View):
    async def get(self, request, *args, id: int, **kwargs):
        routine = await Routine.objects.aget(id=id)
        data = await sync_to_async(routine.to_dto)()
        return JsonResponse(asdict(data))
