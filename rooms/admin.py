from django.contrib import admin
from .models import Room, RoomAvailability

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'room_type', 'capacity', 'building', 'floor', 'is_available']
    list_filter = ['room_type', 'is_available', 'building']
    search_fields = ['name', 'building']
    filter_horizontal = ['equipment']  # Nice UI for many-to-many

@admin.register(RoomAvailability)
class RoomAvailabilityAdmin(admin.ModelAdmin):
    list_display = ['room', 'start_datetime', 'end_datetime', 'reason']
    list_filter = ['room', 'start_datetime']
    date_hierarchy = 'start_datetime'