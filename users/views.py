from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'dashboard.html', {
        'user': request.user
    })
@login_required
def schedule_list(request):
    from scheduling.models import Schedule
    from datetime import date
    
    schedules = Schedule.objects.filter(date__gte=date.today()).order_by('date', 'timeslot')[:20]
    
    return render(request, 'schedule_list.html', {
        'schedules': schedules
    })
@login_required
def room_list(request):
    from rooms.models import Room
    
    rooms = Room.objects.filter(is_available=True).order_by('building', 'name')
    
    return render(request, 'room_list.html', {
        'rooms': rooms
    })