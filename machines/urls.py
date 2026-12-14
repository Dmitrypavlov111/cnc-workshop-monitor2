from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('machine/<int:pk>/', views.machine_detail, name='machine_detail'),
    path('warehouse/', views.warehouse_list, name='warehouse_list'),
    path('warehouse/add/', views.add_material, name='add_material'),
    path('warehouse/edit/<int:pk>/', views.edit_material, name='edit_material'),
    path('warehouse/history/', views.inventory_history, name='inventory_history'),
    path('finished/', views.finished_list, name='finished_list'),
    path('finished/part/add/', views.add_part, name='add_part'),
]
