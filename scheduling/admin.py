from django.contrib import admin
from .models import Subject, TimeSlot, Schedule, RoomReservation

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'default_teacher', 'hours_per_week', 'session_duration', 'is_active']
    list_filter = ['is_active', 'default_teacher']
    search_fields = ['code', 'name']
    filter_horizontal = ['required_equipment']

@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'name', 'is_active']
    list_filter = ['day_of_week', 'is_active']

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ['subject', 'teacher', 'group', 'room', 'date', 'timeslot', 'status']
    list_filter = ['status', 'date', 'subject', 'teacher', 'room']
    search_fields = ['subject__code', 'teacher__user__last_name', 'group__name']
    date_hierarchy = 'date'
    readonly_fields = ['created_at', 'updated_at', 'created_by']
    
    def save_model(self, request, obj, form, change):
        if not change:  # If creating new object
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

@admin.register(RoomReservation)
class RoomReservationAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'room', 'date', 'timeslot', 'status', 'created_at']
    list_filter = ['status', 'date']
    search_fields = ['teacher__user__last_name', 'room__name', 'purpose']
    date_hierarchy = 'date'