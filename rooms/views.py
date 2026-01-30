from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Room

@login_required
def room_list(request):
    """List all rooms"""
    rooms = Room.objects.filter(is_available=True).order_by('building', 'name')
    return render(request, 'rooms/room_list.html', {'rooms': rooms})


@login_required
def room_availability(request):
    """Check room availability"""
    rooms = Room.objects.filter(is_available=True)
    return render(request, 'rooms/room_availability.html', {'rooms': rooms})