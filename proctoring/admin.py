from django.contrib import admin
from .models import ProctoringViolation

@admin.register(ProctoringViolation)
class ProctoringViolationAdmin(admin.ModelAdmin):
    list_display = ('attempt', 'violation_type', 'description', 'detected_at')
    list_filter = ('violation_type', 'detected_at')
    search_fields = ('attempt__student__username',)
    readonly_fields = ('detected_at',)
