from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Count
from scheduling.models import Schedule
from datetime import date, timedelta

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.get_full_name() or user.username}!')
                return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    
    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('login')


@login_required
def dashboard(request):
    """
    Dashboard view - shows different content based on user type
    """
    user = request.user
    context = {
        'today': date.today(),
    }
    
    # Get user profile
    try:
        profile = user.profile
        user_type = profile.user_type
    except:
        user_type = 'admin' if user.is_staff else None
    
    # Admin Dashboard
    if user.is_staff or user_type == 'admin':
        today = date.today()
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=6)
        
        context.update({
            'total_schedules': Schedule.objects.filter(date__gte=today).count(),
            'today_schedules': Schedule.objects.filter(date=today).count(),
            'this_week_schedules': Schedule.objects.filter(date__range=[week_start, week_end]).count(),
            'upcoming_schedules': Schedule.objects.filter(date__gte=today).order_by('date', 'timeslot')[:10],
        })
        return render(request, 'users/dashboard_admin.html', context)
    
    # Teacher Dashboard
    elif user_type == 'teacher':
        try:
            teacher = user.teacher_profile
            today = date.today()
            
            context.update({
                'teacher': teacher,
                'today_classes': Schedule.objects.filter(teacher=teacher, date=today).order_by('timeslot'),
                'upcoming_classes': Schedule.objects.filter(teacher=teacher, date__gte=today).order_by('date', 'timeslot')[:10],
                'total_weekly_hours': Schedule.objects.filter(
                    teacher=teacher,
                    date__week=today.isocalendar()[1]
                ).count() * 1.5,  # Assuming 1.5 hours per session
            })
            return render(request, 'users/dashboard_teacher.html', context)
        except:
            messages.error(request, 'Teacher profile not found.')
            return redirect('profile')
    
    # Student Dashboard
    elif user_type == 'student':
        try:
            student = user.student_profile
            group = student.group
            today = date.today()
            
            context.update({
                'student': student,
                'group': group,
                'today_classes': Schedule.objects.filter(group=group, date=today).order_by('timeslot'),
                'upcoming_classes': Schedule.objects.filter(group=group, date__gte=today).order_by('date', 'timeslot')[:10],
            })
            return render(request, 'users/dashboard_student.html', context)
        except:
            messages.error(request, 'Student profile not found.')
            return redirect('profile')
    
    return render(request, 'users/dashboard.html', context)


@login_required
def profile_view(request):
    return render(request, 'users/profile.html')