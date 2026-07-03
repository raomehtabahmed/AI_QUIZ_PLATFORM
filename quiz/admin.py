from django.contrib import admin
from .models import Quiz, Question, QuestionOption

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by', 'is_published', 'total_questions', 'created_at')
    list_filter = ('is_published', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text', 'quiz', 'question_type', 'marks', 'order')
    list_filter = ('question_type', 'quiz')
    search_fields = ('question_text',)

@admin.register(QuestionOption)
class QuestionOptionAdmin(admin.ModelAdmin):
    list_display = ('option_text', 'question', 'is_correct', 'order')
    list_filter = ('is_correct',)
    search_fields = ('option_text',)
