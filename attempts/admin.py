from django.contrib import admin
from .models import QuizAttempt, StudentAnswer

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('student', 'quiz', 'status', 'score', 'percentage_score', 'is_passed', 'started_at')
    list_filter = ('status', 'is_passed', 'started_at')
    search_fields = ('student__username', 'quiz__title')
    readonly_fields = ('started_at', 'submitted_at')

@admin.register(StudentAnswer)
class StudentAnswerAdmin(admin.ModelAdmin):
    list_display = ('attempt', 'question', 'is_correct', 'marks_obtained')
    list_filter = ('is_correct',)
    search_fields = ('attempt__student__username', 'question__question_text')
