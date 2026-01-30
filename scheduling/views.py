from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Schedule, Subject, RoomReservation
from users.models import Teacher, StudentGroup
from datetime import date, timedelta

@login_required
def schedule_list(request):
    """List all schedules"""
    schedules = Schedule.objects.filter(date__gte=date.today()).order_by('date', 'timeslot')[:50]
    return render(request, 'scheduling/schedule_list.html', {'schedules': schedules})


@login_required
def schedule_create(request):
    """Create new schedule - placeholder for now"""
    messages.info(request, 'Schedule creation coming soon!')
    return redirect('schedule_list')


@login_required
def schedule_edit(request, pk):
    """Edit schedule - placeholder"""
    messages.info(request, 'Schedule editing coming soon!')
    return redirect('schedule_list')


@login_required
def schedule_delete(request, pk):
    """Delete schedule - placeholder"""
    messages.info(request, 'Schedule deletion coming soon!')
    return redirect('schedule_list')


@login_required
def teacher_schedule(request):
    """Teacher's personal schedule"""
    try:
        teacher = request.user.teacher_profile
        today = date.today()
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)
        
        schedules = Schedule.objects.filter(
            teacher=teacher,
            date__range=[week_start, week_end]
        ).order_by('date', 'timeslot')
        
        return render(request, 'scheduling/teacher_schedule.html', {
            'schedules': schedules,
            'week_start': week_start,
            'week_end': week_end
        })
    except:
        messages.error(request, 'Teacher profile not found.')
        return redirect('dashboard')


@login_required
def student_schedule(request):
    """Student's group schedule"""
    try:
        student = request.user.student_profile
        group = student.group
        today = date.today()
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)
        
        schedules = Schedule.objects.filter(
            group=group,
            date__range=[week_start, week_end]
        ).order_by('date', 'timeslot')
        
        return render(request, 'scheduling/student_schedule.html', {
            'schedules': schedules,
            'group': group,
            'week_start': week_start,
            'week_end': week_end
        })
    except:
        messages.error(request, 'Student profile not found.')
        return redirect('dashboard')


@login_required
def subject_list(request):
    """List all subjects"""
    subjects = Subject.objects.filter(is_active=True)
    return render(request, 'scheduling/subject_list.html', {'subjects': subjects})


@login_required
def room_reservation_create(request):
    """Create room reservation - placeholder"""
    messages.info(request, 'Room reservation coming soon!')
    return redirect('dashboard')