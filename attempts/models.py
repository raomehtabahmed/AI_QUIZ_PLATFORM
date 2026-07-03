from django.db import models
from django.contrib.auth.models import User
from quiz.models import Quiz, Question, QuestionOption

class QuizAttempt(models.Model):
    STATUS_CHOICES = (
        ('started', 'Started'),
        ('in_progress', 'In Progress'),
        ('submitted', 'Submitted'),
        ('graded', 'Graded'),
    )
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_attempts')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    started_at = models.DateTimeField(auto_now_add=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='started')
    score = models.FloatField(null=True, blank=True)
    total_marks = models.FloatField(default=0)
    is_passed = models.BooleanField(default=False)
    violation_count = models.IntegerField(default=0)
    auto_submitted = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-started_at']
        unique_together = ('student', 'quiz')
    
    def __str__(self):
        return f"{self.student.get_full_name()} - {self.quiz.title}"
    
    def percentage_score(self):
        if self.total_marks == 0:
            return 0
        return round((self.score / self.total_marks) * 100, 2)


class StudentAnswer(models.Model):
    attempt = models.ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.ForeignKey(QuestionOption, on_delete=models.SET_NULL, null=True, blank=True)
    text_answer = models.TextField(null=True, blank=True)
    is_correct = models.BooleanField(default=False)
    marks_obtained = models.FloatField(default=0)
    answered_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('attempt', 'question')
    
    def __str__(self):
        return f"{self.attempt.student} - {self.question.question_text[:30]}"
