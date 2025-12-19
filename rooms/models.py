from django.db import models
from equipment.models import Equipment

class Room(models.Model):
    """
    Classroom/Room entity
    """
    ROOM_TYPES = [
        ('classroom', 'Classroom'),
        ('lab', 'Laboratory'),
        ('amphitheater', 'Amphitheater'),
        ('meeting', 'Meeting Room'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPES, default='classroom')
    capacity = models.IntegerField(help_text="Maximum number of students")
    floor = models.CharField(max_length=10, blank=True)
    building = models.CharField(max_length=100, blank=True)
    equipment = models.ManyToManyField(Equipment, blank=True, related_name='rooms')
    is_available = models.BooleanField(default=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['building', 'floor', 'name']
        verbose_name = "Room"
        verbose_name_plural = "Rooms"
    
    def __str__(self):
        return f"{self.name} (Capacity: {self.capacity})"
    
    def get_equipment_list(self):
        """Return comma-separated list of equipment"""
        return ", ".join([eq.name for eq in self.equipment.all()])
    
    def matches_requirements(self, required_capacity, required_equipment_ids):
        """
        Check if room meets requirements
        """
        # Check capacity
        if self.capacity < required_capacity:
            return False
        
        # Check equipment
        room_equipment_ids = set(self.equipment.values_list('id', flat=True))
        required_ids = set(required_equipment_ids)
        
        return required_ids.issubset(room_equipment_ids)


class RoomAvailability(models.Model):
    """
    Track when rooms are blocked/unavailable
    """
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='availability_blocks')
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    reason = models.CharField(max_length=200)
    created_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Room Availability Block"
        verbose_name_plural = "Room Availability Blocks"
        ordering = ['-start_datetime']
    
    def __str__(self):
        return f"{self.room.name} - {self.start_datetime.strftime('%Y-%m-%d %H:%M')} to {self.end_datetime.strftime('%H:%M')}"