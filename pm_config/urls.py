"""Project Management System URL Configuration

The `urlpatterns` list routes URLs to views.
"""
from django.conf.urls import url, include
from django.contrib import admin

urlpatterns = [
    url(r'^admin/', admin.site.urls),
    url(r'^myapp/', include('myapp.urls', namespace='myapp')),
]
