from django.urls import path
from . import views

urlpatterns = [
    path('log-violation/', views.log_violation, name='log-violation'),
    path('logs/<int:attempt_id>/', views.violation_logs, name='violation-logs'),
]
