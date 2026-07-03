from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods, require_POST
from django.db.models import Q
from .models import Quiz, Question, QuestionOption
from attempts.models import QuizAttempt, StudentAnswer
from users.models import UserProfile
import json


@login_required
def teacher_dashboard(request):
    """Teacher dashboard with quiz management"""
    user = request.user
    profile = user.profile if hasattr(user, 'profile') else None
    
    if not profile or profile.role != 'teacher':
        messages.error(request, 'Access denied. Teacher role required.')
        return redirect('login')
    
    quizzes = Quiz.objects.filter(created_by=user)
    
    # Stats
    total_quizzes = quizzes.count()
    total_attempts = QuizAttempt.objects.filter(quiz__created_by=user).count()
    published_quizzes = quizzes.filter(is_published=True).count()
    
    context = {
        'quizzes': quizzes,
        'total_quizzes': total_quizzes,
        'total_attempts': total_attempts,
        'published_quizzes': published_quizzes,
    }
    return render(request, 'teacher/dashboard.html', context)


@login_required
def admin_dashboard(request):
    """Admin dashboard with system stats"""
    user = request.user
    profile = user.profile if hasattr(user, 'profile') else None
    
    if not profile or profile.role != 'admin':
        messages.error(request, 'Access denied. Admin role required.')
        return redirect('login')
    
    total_users = UserProfile.objects.count()
    total_students = UserProfile.objects.filter(role='student').count()
    total_teachers = UserProfile.objects.filter(role='teacher').count()
    total_quizzes = Quiz.objects.count()
    total_attempts = QuizAttempt.objects.count()
    
    users = UserProfile.objects.all().select_related('user')
    
    context = {
        'total_users': total_users,
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_quizzes': total_quizzes,
        'total_attempts': total_attempts,
        'users': users,
    }
    return render(request, 'admin/dashboard.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def create_quiz(request):
    """Create a new quiz"""
    user = request.user
    profile = user.profile if hasattr(user, 'profile') else None
    
    if not profile or profile.role != 'teacher':
        messages.error(request, 'Access denied.')
        return redirect('login')
    
    if request.method == 'POST':
        title = request.POST.get('title', '')
        description = request.POST.get('description', '')
        duration_minutes = request.POST.get('duration_minutes', 60)
        passing_score = request.POST.get('passing_score', 40)
        
        try:
            quiz = Quiz.objects.create(
                title=title,
                description=description,
                created_by=user,
                duration_minutes=int(duration_minutes),
                passing_score=int(passing_score),
            )
            messages.success(request, 'Quiz created successfully!')
            return redirect('edit-quiz', quiz_id=quiz.id)
        except Exception as e:
            messages.error(request, f'Error creating quiz: {str(e)}')
    
    return render(request, 'teacher/quiz_builder.html', {'edit_mode': False})


@login_required
@require_http_methods(["GET", "POST"])
def edit_quiz(request, quiz_id):
    """Edit quiz details and questions"""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    user = request.user
    
    if quiz.created_by != user:
        messages.error(request, 'Permission denied.')
        return redirect('teacher-dashboard')
    
    if request.method == 'POST':
        quiz.title = request.POST.get('title', quiz.title)
        quiz.description = request.POST.get('description', quiz.description)
        quiz.duration_minutes = int(request.POST.get('duration_minutes', quiz.duration_minutes))
        quiz.passing_score = int(request.POST.get('passing_score', quiz.passing_score))
        quiz.shuffle_questions = request.POST.get('shuffle_questions') == 'on'
        quiz.allow_review = request.POST.get('allow_review') == 'on'
        quiz.save()
        messages.success(request, 'Quiz updated successfully!')
    
    questions = quiz.questions.all().prefetch_related('options')
    context = {
        'quiz': quiz,
        'questions': questions,
        'edit_mode': True,
    }
    return render(request, 'teacher/quiz_builder.html', context)


@login_required
@require_POST
def add_question(request, quiz_id):
    """Add question to quiz via AJAX"""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    
    if quiz.created_by != request.user:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)
    
    try:
        data = json.loads(request.body)
        question_text = data.get('question_text', '')
        question_type = data.get('question_type', 'mcq')
        marks = int(data.get('marks', 1))
        
        order = quiz.questions.count() + 1
        question = Question.objects.create(
            quiz=quiz,
            question_text=question_text,
            question_type=question_type,
            marks=marks,
            order=order,
        )
        
        quiz.total_questions = quiz.questions.count()
        quiz.save()
        
        return JsonResponse({
            'success': True,
            'question_id': question.id,
            'order': order,
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)


@login_required
@require_POST
def add_option(request, question_id):
    """Add option to question via AJAX"""
    question = get_object_or_404(Question, id=question_id)
    
    if question.quiz.created_by != request.user:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)
    
    try:
        data = json.loads(request.body)
        option_text = data.get('option_text', '')
        is_correct = data.get('is_correct', False)
        
        order = question.options.count() + 1
        option = QuestionOption.objects.create(
            question=question,
            option_text=option_text,
            is_correct=is_correct,
            order=order,
        )
        
        return JsonResponse({
            'success': True,
            'option_id': option.id,
            'order': order,
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)


@login_required
@require_POST
def publish_quiz(request, quiz_id):
    """Publish quiz"""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    
    if quiz.created_by != request.user:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)
    
    if quiz.questions.count() == 0:
        return JsonResponse({'success': False, 'error': 'Add at least one question'}, status=400)
    
    quiz.is_published = True
    quiz.save()
    messages.success(request, 'Quiz published successfully!')
    
    return redirect('teacher-dashboard')


@login_required
def delete_quiz(request, quiz_id):
    """Delete quiz"""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    
    if quiz.created_by != request.user:
        messages.error(request, 'Permission denied.')
        return redirect('teacher-dashboard')
    
    quiz.delete()
    messages.success(request, 'Quiz deleted successfully!')
    return redirect('teacher-dashboard')


@login_required
def quiz_results(request, quiz_id):
    """View quiz results and analytics with cheating detection"""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    user = request.user
    profile = user.profile if hasattr(user, 'profile') else None
    
    if profile.role == 'teacher' and quiz.created_by != user:
        messages.error(request, 'Permission denied.')
        return redirect('teacher-dashboard')
    
    attempts = QuizAttempt.objects.filter(quiz=quiz).select_related('student').prefetch_related('violations')
    
    if profile.role == 'student':
        attempts = attempts.filter(student=user)
    
    # Process attempts with violation data
    attempts_data = []
    total_attempts = attempts.count()
    total_score = 0
    passed_count = 0
    
    for attempt in attempts:
        violation_count = attempt.violations.count()
        has_cheated = attempt.auto_submitted or violation_count > 0
        
        score = attempt.score if attempt.score is not None else 0
        percentage = attempt.percentage_score()
        total_score += percentage
        
        if attempt.is_passed:
            passed_count += 1
        
        attempts_data.append({
            'attempt': attempt,
            'score': score,
            'percentage': percentage,
            'violation_count': violation_count,
            'has_cheated': has_cheated,
            'violations': attempt.violations.all(),
            'is_passed': attempt.is_passed,
            'status_badge': get_status_badge(attempt),
        })
    
    # Calculate statistics
    average_score = round(total_score / total_attempts, 2) if total_attempts > 0 else 0
    pass_percentage = round((passed_count / total_attempts * 100), 2) if total_attempts > 0 else 0
    cheating_attempts = sum(1 for ad in attempts_data if ad['has_cheated'])
    
    # Sort by score descending
    attempts_data.sort(key=lambda x: x['percentage'], reverse=True)
    
    context = {
        'quiz': quiz,
        'attempts_data': attempts_data,
        'total_attempts': total_attempts,
        'average_score': average_score,
        'pass_percentage': pass_percentage,
        'passed_count': passed_count,
        'cheating_attempts': cheating_attempts,
        'is_teacher': profile.role == 'teacher',
    }
    return render(request, 'teacher/quiz_results.html', context)


def get_status_badge(attempt):
    """Get status badge for attempt"""
    if attempt.auto_submitted:
        return {'text': '⛔ CANCELLED', 'color': 'red', 'bg': 'bg-red-500/20', 'border': 'border-red-500/50'}
    elif attempt.violation_count > 0:
        return {'text': '⚠️ VIOLATION', 'color': 'orange', 'bg': 'bg-orange-500/20', 'border': 'border-orange-500/50'}
    elif attempt.is_passed:
        return {'text': '✅ PASSED', 'color': 'green', 'bg': 'bg-green-500/20', 'border': 'border-green-500/50'}
    else:
        return {'text': '❌ FAILED', 'color': 'red', 'bg': 'bg-red-500/20', 'border': 'border-red-500/50'}
