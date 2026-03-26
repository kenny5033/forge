from django.contrib import admin
from . import models


@admin.register(models.Workout)
class WorkoutAdmin(admin.ModelAdmin):
    pass


@admin.register(models.Routine)
class RoutineAdmin(admin.ModelAdmin):
    pass
