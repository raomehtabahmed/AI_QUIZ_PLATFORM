from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from attempts.models import QuizAttempt
from .models import ProctoringViolation


def get_client_ip(request):
    """Get client IP address from request"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


@login_required
@require_POST
def log_violation(request):
    """Log proctoring violation"""
    try:
        import json
        data = json.loads(request.body)
        
        attempt_id = data.get('attempt_id')
        violation_type = data.get('violation_type')
        description = data.get('description', '')
        
        attempt = get_object_or_404(QuizAttempt, id=attempt_id)
        
        if attempt.student != request.user:
            return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)
        
        # Create violation record
        violation = ProctoringViolation.objects.create(
            attempt=attempt,
            violation_type=violation_type,
            description=description,
            student_ip=get_client_ip(request),
        )
        
        # Increment violation count
        attempt.violation_count += 1
        
        # Auto-submit if 2 or more violations (changed from 3)
        auto_submitted = False
        if attempt.violation_count >= 2:
            from django.utils import timezone
            attempt.status = 'submitted'
            attempt.submitted_at = timezone.now()
            attempt.auto_submitted = True
            auto_submitted = True
            
            # Set score to 0 due to violation - DO NOT calculate score
            attempt.score = 0
            attempt.is_passed = False
        
        attempt.save()
        
        return JsonResponse({
            'success': True,
            'violation_count': attempt.violation_count,
            'auto_submitted': auto_submitted,
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)


@login_required
def violation_logs(request, attempt_id):
    """Get all violation logs for an attempt"""
    attempt = get_object_or_404(QuizAttempt, id=attempt_id)
    
    if attempt.student != request.user:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)
    
    violations = ProctoringViolation.objects.filter(attempt=attempt).values(
        'id', 'violation_type', 'description', 'detected_at'
    )
    
    return JsonResponse({
        'success': True,
        'violations': list(violations),
        'count': violations.count(),
    })
