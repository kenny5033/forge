from dataclasses import dataclass
from typing import Collection
from django.db import models

PUSH = ("push", "Push")
PULL = ("pull", "Pull")
CORE = ("core", "Core")
LEGS = ("legs", "Legs")
WORKOUT_TYPES = (PUSH, PULL, CORE, LEGS)

HOLD = ("hold", "Hold")
STRENGTH = ("strength", "Strength")
STAMINA = ("stamina", "Stamina")
WORKOUT_MODIFIERS = (HOLD, STRENGTH, STAMINA)


@dataclass
class WorkoutDTO:
    id: int
    name: str
    type: str
    modifier: str


class Workout(models.Model):
    name = models.CharField(max_length=30)
    type = models.CharField(max_length=30, choices=WORKOUT_TYPES)
    modifer = models.CharField(
        max_length=30, choices=WORKOUT_MODIFIERS, blank=True, default=""
    )

    def __str__(self):
        return self.name

    def to_dto(self) -> WorkoutDTO:
        return WorkoutDTO(
            id=self.id, name=self.name, type=self.type, modifier=self.modifer
        )


@dataclass
class RoutineDTO:
    id: int
    name: str
    workouts: Collection[WorkoutDTO]


class Routine(models.Model):
    name = models.CharField(max_length=30)
    workouts = models.ManyToManyField(Workout)

    def __str__(self):
        return self.name

    def to_dto(self) -> RoutineDTO:
        return RoutineDTO(
            id=self.id,
            name=self.name,
            workouts=[workout.to_dto() for workout in self.workouts.all()],
        )
