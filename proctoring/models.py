from django.db import models
from django.contrib.auth.models import User
from attempts.models import QuizAttempt

class ProctoringViolation(models.Model):
    VIOLATION_TYPES = (
        ('tab_switch', 'Tab Switch'),
        ('window_blur', 'Window Blur'),
        ('full_screen', 'Full Screen Exit'),
        ('unusual_activity', 'Unusual Activity'),
    )
    
    attempt = models.ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name='violations')
    violation_type = models.CharField(max_length=20, choices=VIOLATION_TYPES)
    description = models.TextField()
    detected_at = models.DateTimeField(auto_now_add=True)
    student_ip = models.GenericIPAddressField(null=True, blank=True)
    
    class Meta:
        ordering = ['-detected_at']
    
    def __str__(self):
        return f"{self.attempt.student} - {self.violation_type}"
