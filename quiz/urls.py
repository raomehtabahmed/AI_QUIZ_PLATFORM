from django.urls import path
from . import views

urlpatterns = [
    path('teacher/', views.teacher_dashboard, name='teacher-dashboard'),
    path('admin/', views.admin_dashboard, name='admin-dashboard'),
    path('create/', views.create_quiz, name='create-quiz'),
    path('<int:quiz_id>/edit/', views.edit_quiz, name='edit-quiz'),
    path('<int:quiz_id>/publish/', views.publish_quiz, name='publish-quiz'),
    path('<int:quiz_id>/delete/', views.delete_quiz, name='delete-quiz'),
    path('<int:quiz_id>/results/', views.quiz_results, name='quiz-results'),
    path('question/add/<int:quiz_id>/', views.add_question, name='add-question'),
    path('option/add/<int:question_id>/', views.add_option, name='add-option'),
]
