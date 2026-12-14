from django.urls import path
from . import views

urlpatterns = [
    path('machine/<int:pk>/', views.machine_detail, name='machine_detail'),
]
