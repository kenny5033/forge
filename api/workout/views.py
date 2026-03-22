from django.http import HttpResponse
from django.views import View


class Workout(View):
    async def get(self, request, *args, **kwargs):
        return HttpResponse(b"Under construction")
