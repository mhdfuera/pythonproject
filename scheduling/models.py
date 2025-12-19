from django.db import models
from django.core.exceptions import ValidationError
from users.models import Teacher, StudentGroup
from rooms.models import Room
from equipment.models import Equipment

class Subject(models.Model):
    """
    Course/Subject to be scheduled
    """
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    default_teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True)
    required_equipment = models.ManyToManyField(Equipment, blank=True)
    hours_per_week = models.IntegerField(default=1, help_text="Number of hours per week")
    session_duration = models.IntegerField(default=90, help_text="Duration in minutes")
    color = models.CharField(max_length=7, default='#3788d8', help_text="Color for calendar display")
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['code']
    
    def __str__(self):
        return f"{self.code} - {self.name}"


class TimeSlot(models.Model):
    """
    Predefined time slots for scheduling
    """
    DAYS_OF_WEEK = [
        (0, 'Monday'),
        (1, 'Tuesday'),
        (2, 'Wednesday'),
        (3, 'Thursday'),
        (4, 'Friday'),
        (5, 'Saturday'),
        (6, 'Sunday'),
    ]
    
    day_of_week = models.IntegerField(choices=DAYS_OF_WEEK)
    start_time = models.TimeField()
    end_time = models.TimeField()
    name = models.CharField(max_length=50, blank=True, help_text="e.g., 'Morning Session 1'")
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['day_of_week', 'start_time']
        unique_together = ['day_of_week', 'start_time', 'end_time']
    
    def __str__(self):
        day_name = dict(self.DAYS_OF_WEEK)[self.day_of_week]
        return f"{day_name} {self.start_time.strftime('%H:%M')} - {self.end_time.strftime('%H:%M')}"
    
    def clean(self):
        if self.start_time >= self.end_time:
            raise ValidationError("Start time must be before end time")


class Schedule(models.Model):
    """
    Main scheduling entity - represents a scheduled class
    """
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    group = models.ForeignKey(StudentGroup, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    timeslot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE)
    
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    notes = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True)
    
    class Meta:
        ordering = ['date', 'timeslot']
        verbose_name = "Schedule"
        verbose_name_plural = "Schedules"
        # Prevent double booking
        unique_together = [
            ['room', 'timeslot', 'date'],
            ['teacher', 'timeslot', 'date'],
            ['group', 'timeslot', 'date'],
        ]
    
    def __str__(self):
        return f"{self.subject.code} - {self.group.name} - {self.date} {self.timeslot}"
    
    def clean(self):
        """
        Validation to prevent conflicts
        """
        # Check room capacity
        if self.room.capacity < self.group.student_count:
            raise ValidationError(
                f"Room {self.room.name} capacity ({self.room.capacity}) "
                f"is less than group size ({self.group.student_count})"
            )
        
        # Check equipment requirements
        required_equipment = set(self.subject.required_equipment.values_list('id', flat=True))
        room_equipment = set(self.room.equipment.values_list('id', flat=True))
        
        if not required_equipment.issubset(room_equipment):
            missing = required_equipment - room_equipment
            raise ValidationError(
                f"Room {self.room.name} is missing required equipment"
            )
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


class RoomReservation(models.Model):
    """
    Room reservation requests by teachers
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ]
    
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    timeslot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE)
    date = models.DateField()
    purpose = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    reviewed_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_reservations')
    review_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.teacher.user.get_full_name()} - {self.room.name} - {self.date}"