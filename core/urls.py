from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Authentication
    path('', views.index, name='login'),
    path('logout/', views.logout, name='logout'),

    # Dashboards
    path('managerDashboard/', views.managerDashboard, name='managerDashboard'),
    path('employeeDashboard/', views.employeeDashboard, name='employeeDashboard'),
    path('coachDashboard/', views.coachDashboard, name='coachDashboard'),

    # Attendance
    path('employeeAttendance/', views.employeeAttendance, name='employeeAttendance'),
    path('coachAttendance/<int:pk>', views.coachAttendance, name='coachAttendance'),

    # Apps (decorators applied at view level inside each app)
    path('user/', include(('user.urls', 'user'), namespace='user')),
    path('schedule/', include(('schedule.urls', 'schedule'), namespace='schedule')),
    path('equipment/', include(('equipment.urls', 'equipment'), namespace='equipment')),
    path('package/', include(('package.urls', 'package'), namespace='package')),
    path('member/', include(('member.urls', 'member'), namespace='member')),
    path('coach/', include(('coach.urls', 'coach'), namespace='coach')),
    path('transaction/', include(('transaction.urls', 'transaction'), namespace='transaction')),
]
