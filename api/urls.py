from django.urls import path
from . import views

urlpatterns = [
    path('projects/', views.projects_api),
    path('shots/', views.shots_api),
]