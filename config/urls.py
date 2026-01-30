from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from users import views as user_views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('dashboard/', user_views.dashboard, name='dashboard'),
    path('schedules/', user_views.schedule_list, name='schedule_list'),
    path('rooms/', user_views.room_list, name='room_list'),
    path('', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)