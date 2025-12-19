from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    """
    Extended user profile for all users
    """
    USER_TYPES = [
        ('admin', 'Administrator'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    user_type = models.CharField(max_length=20, choices=USER_TYPES)
    phone = models.CharField(max_length=20, blank=True)
    photo = models.ImageField(upload_to='user_photos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} ({self.get_user_type_display()})"


class Teacher(models.Model):
    """
    Teacher-specific information
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher_profile')
    employee_id = models.CharField(max_length=50, unique=True)
    department = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100, blank=True)
    max_hours_per_week = models.IntegerField(default=20, help_text="Maximum teaching hours per week")
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['user__last_name', 'user__first_name']
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.employee_id}"
    
    def get_weekly_hours(self):
        """Calculate current weekly teaching hours"""
        # TODO: Implement when Schedule model is ready
        pass


class TeacherAvailability(models.Model):
    """
    Track when teachers are unavailable
    """
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='unavailability')
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    reason = models.CharField(max_length=200)
    is_recurring = models.BooleanField(default=False, help_text="Repeats weekly")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Teacher Unavailability"
        verbose_name_plural = "Teacher Unavailabilities"
        ordering = ['-start_datetime']
    
    def __str__(self):
        return f"{self.teacher.user.get_full_name()} - {self.start_datetime.strftime('%Y-%m-%d %H:%M')}"


class StudentGroup(models.Model):
    """
    Student groups/classes
    """
    name = models.CharField(max_length=100, unique=True)
    level = models.CharField(max_length=50, help_text="e.g., L1, L2, M1, etc.")
    specialization = models.CharField(max_length=100, blank=True)
    academic_year = models.CharField(max_length=9, help_text="e.g., 2024-2025")
    student_count = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['academic_year', 'level', 'name']
        verbose_name = "Student Group"
        verbose_name_plural = "Student Groups"
    
    def __str__(self):
        return f"{self.name} ({self.level}) - {self.student_count} students"


class Student(models.Model):
    """
    Individual student information
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    student_id = models.CharField(max_length=50, unique=True)
    group = models.ForeignKey(StudentGroup, on_delete=models.SET_NULL, null=True, related_name='students')
    enrollment_date = models.DateField()
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['group', 'user__last_name']
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.student_id}"