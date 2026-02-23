"""App-level URL configuration for workshop."""
from django.urls import path

from . import views

app_name = "workshop"

urlpatterns = [
    path("", views.home, name="home"),
    path("guestbook/", views.guestbook, name="guestbook"),
    path("about/", views.about, name="about"),
    path("debug/request/", views.debug_request, name="debug_request"),
]
