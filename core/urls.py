"""
URL configuration for core project.
"""
from django.contrib import admin
from django.urls import path, include
from machines.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='dashboard'),
    path('', include('machines.urls')),
]
