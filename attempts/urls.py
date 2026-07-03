from django.urls import path
from . import views

urlpatterns = [
    path('student/', views.student_dashboard, name='student-dashboard'),
    path('start/<int:quiz_id>/', views.start_quiz, name='start-quiz'),
    path('<int:quiz_id>/attempt/', views.quiz_attempt, name='quiz-attempt'),
    path('<int:attempt_id>/save-answer/', views.save_answer, name='save-answer'),
    path('<int:attempt_id>/submit/', views.submit_quiz, name='submit-quiz'),
    path('<int:attempt_id>/results/', views.student_results, name='student-results'),
]
