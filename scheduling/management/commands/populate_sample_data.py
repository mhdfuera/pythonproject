from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from equipment.models import Equipment
from rooms.models import Room
from users.models import Teacher, StudentGroup, UserProfile
from scheduling.models import Subject, TimeSlot
from datetime import time

class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating sample data...')
        
        # Equipment
        projector = Equipment.objects.create(name='Projector', quantity_total=10)
        computers = Equipment.objects.create(name='Computers (30 units)', quantity_total=5)
        whiteboard = Equipment.objects.create(name='Interactive Whiteboard', quantity_total=8)
        
        # Rooms
        room1 = Room.objects.create(name='A101', room_type='classroom', capacity=30, building='Building A', floor='1')
        room1.equipment.add(projector, whiteboard)
        
        room2 = Room.objects.create(name='B205', room_type='lab', capacity=25, building='Building B', floor='2')
        room2.equipment.add(projector, computers, whiteboard)
        
        room3 = Room.objects.create(name='Amphi C', room_type='amphitheater', capacity=150, building='Building C', floor='Ground')
        room3.equipment.add(projector)
        
        # Teachers
        user1 = User.objects.create_user('prof.khalil', 'khalil@example.com', 'password123')
        user1.first_name = 'Samia'
        user1.last_name = 'KHALIL'
        user1.save()
        
        teacher1 = Teacher.objects.create(
            user=user1,
            employee_id='EMP001',
            department='Computer Science',
            specialization='Algorithms'
        )
        
        # Student Groups
        group1 = StudentGroup.objects.create(
            name='L3-INFO-A',
            level='L3',
            specialization='Computer Science',
            academic_year='2024-2025',
            student_count=28
        )
        
        group2 = StudentGroup.objects.create(
            name='M1-INFO-B',
            level='M1',
            specialization='Software Engineering',
            academic_year='2024-2025',
            student_count=22
        )
        
        # Subjects
        algo = Subject.objects.create(
            code='INF301',
            name='Algorithms and Data Structures',
            default_teacher=teacher1,
            hours_per_week=4,
            session_duration=90
        )
        algo.required_equipment.add(projector)
        
        prog = Subject.objects.create(
            code='INF302',
            name='Advanced Programming',
            default_teacher=teacher1,
            hours_per_week=6,
            session_duration=120
        )
        prog.required_equipment.add(projector, computers)
        
        # TimeSlots
        TimeSlot.objects.create(day_of_week=0, start_time=time(8, 30), end_time=time(10, 0), name='Morning 1')
        TimeSlot.objects.create(day_of_week=0, start_time=time(10, 15), end_time=time(11, 45), name='Morning 2')
        TimeSlot.objects.create(day_of_week=0, start_time=time(14, 0), end_time=time(15, 30), name='Afternoon 1')
        TimeSlot.objects.create(day_of_week=0, start_time=time(15, 45), end_time=time(17, 15), name='Afternoon 2')
        
        # Repeat for other days
        for day in range(1, 5):  # Tuesday to Friday
            TimeSlot.objects.create(day_of_week=day, start_time=time(8, 30), end_time=time(10, 0), name='Morning 1')
            TimeSlot.objects.create(day_of_week=day, start_time=time(10, 15), end_time=time(11, 45), name='Morning 2')
            TimeSlot.objects.create(day_of_week=day, start_time=time(14, 0), end_time=time(15, 30), name='Afternoon 1')
            TimeSlot.objects.create(day_of_week=day, start_time=time(15, 45), end_time=time(17, 15), name='Afternoon 2')
        
        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))