from django.urls import path
from . import views

urlpatterns = [path("<int:id>/", views.Routines.as_view(), name="workout")]
