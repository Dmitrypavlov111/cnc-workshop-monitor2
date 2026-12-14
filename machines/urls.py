from django.urls import path
from . import views

urlpatterns = [
    path('machine/<int:pk>/', views.machine_detail, name='machine_detail'),
    path('warehouse/', views.warehouse_list, name='warehouse_list'),
    path('finished/', views.finished_list, name='finished_list'),
]
