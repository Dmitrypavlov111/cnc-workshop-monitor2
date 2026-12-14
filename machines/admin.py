from django.contrib import admin
from .models import Workshop, Machine


@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ('number', 'name', 'status', 'workshop')
    list_filter = ('status', 'workshop')
