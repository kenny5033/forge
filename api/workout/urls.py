from django.urls import path
from . import views

urlpatterns = [path("workout/", views.Workout.as_view(), name="workout")]
