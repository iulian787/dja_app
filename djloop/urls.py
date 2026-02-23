"""Project-level URL configuration.

This is the *root* URLconf. It includes the workshop app's URLs.
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("workshop.urls")),
]
