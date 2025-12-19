from django.contrib import admin
from .models import UserProfile, Teacher, TeacherAvailability, Student, StudentGroup

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'user_type', 'phone']
    list_filter = ['user_type']
    search_fields = ['user__username', 'user__email', 'user__first_name', 'user__last_name']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['user', 'employee_id', 'department', 'max_hours_per_week', 'is_active']
    list_filter = ['department', 'is_active']
    search_fields = ['user__first_name', 'user__last_name', 'employee_id']

@admin.register(TeacherAvailability)
class TeacherAvailabilityAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'start_datetime', 'end_datetime', 'reason', 'is_recurring']
    list_filter = ['is_recurring', 'start_datetime']
    date_hierarchy = 'start_datetime'

@admin.register(StudentGroup)
class StudentGroupAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'specialization', 'student_count', 'academic_year', 'is_active']
    list_filter = ['level', 'academic_year', 'is_active']
    search_fields = ['name', 'specialization']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['user', 'student_id', 'group', 'enrollment_date', 'is_active']
    list_filter = ['group', 'is_active', 'enrollment_date']
    search_fields = ['user__first_name', 'user__last_name', 'student_id']