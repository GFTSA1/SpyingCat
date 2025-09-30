from django.contrib import admin
from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

urlpatterns = [
    path("cats", views.ListCreateCatsView.as_view(), name="cats"),
    path(
        "cats/<int:pk>",
        views.RetrieveUpdateDestroyCatView.as_view(),
    ),
    path("missions", views.MissionView.as_view(), name="missions"),
    path("missions/<int:pk>", views.UpdateDestroyMission.as_view()),
    path("targets/<int:pk>", views.TargetUpdateView.as_view(), name="targets"),
]
