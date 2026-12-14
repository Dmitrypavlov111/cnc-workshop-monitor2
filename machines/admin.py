from django.contrib import admin
from .models import Workshop, Machine, Material, MaterialMovement, Part, FinishedGood, InventoryLog


@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ('number', 'name', 'status', 'workshop', 'model_name', 'serial_number', 'next_maintenance_date')
    list_filter = ('status', 'workshop')
    search_fields = ('name', 'serial_number', 'model_name')


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('name', 'article', 'category', 'current_stock', 'min_stock', 'unit', 'location')
    list_filter = ('category',)
    search_fields = ('name', 'article')


@admin.register(MaterialMovement)
class MaterialMovementAdmin(admin.ModelAdmin):
    list_display = ('material', 'movement_type', 'quantity', 'created_at', 'comment')
    list_filter = ('movement_type', 'created_at')
    search_fields = ('material__name', 'comment')
    date_hierarchy = 'created_at'


@admin.register(Part)
class PartAdmin(admin.ModelAdmin):
    list_display = ('name', 'article', 'material', 'time_norm')
    search_fields = ('name', 'article')


@admin.register(FinishedGood)
class FinishedGoodAdmin(admin.ModelAdmin):
    list_display = ('part', 'quantity', 'location')
    search_fields = ('part__name', 'location')


@admin.register(InventoryLog)
class InventoryLogAdmin(admin.ModelAdmin):
    list_display = ('material', 'user', 'change_amount', 'old_value', 'new_value', 'created_at', 'comment')
    list_filter = ('created_at', 'user')
    search_fields = ('material__name', 'comment')
    date_hierarchy = 'created_at'
    readonly_fields = ('material', 'user', 'change_amount', 'old_value', 'new_value', 'created_at', 'comment')
