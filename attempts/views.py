from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods, require_POST
from django.utils import timezone
from datetime import timedelta
from quiz.models import Quiz, Question, QuestionOption
from .models import QuizAttempt, StudentAnswer
from users.models import UserProfile
import json


@login_required
def student_dashboard(request):
    """Student dashboard with available quizzes"""
    user = request.user
    profile = user.profile if hasattr(user, 'profile') else None
    
    if not profile or profile.role != 'student':
        messages.error(request, 'Access denied. Student role required.')
        return redirect('login')
    
    # Get available quizzes (published)
    available_quizzes = Quiz.objects.filter(is_published=True)
    
    # Get student's attempts
    attempts = QuizAttempt.objects.filter(student=user).select_related('quiz')
    
    # Categorize quizzes
    started_quizzes = []
    pending_quizzes = []
    completed_quizzes = []
    
    for quiz in available_quizzes:
        attempt = attempts.filter(quiz=quiz).first()
        if attempt:
            if attempt.status == 'submitted':
                completed_quizzes.append({
                    'quiz': quiz,
                    'attempt': attempt,
                    'score': attempt.score,
                    'percentage': attempt.percentage_score(),
                    'is_passed': attempt.is_passed,
                })
            else:
                started_quizzes.append({
                    'quiz': quiz,
                    'attempt': attempt,
                })
        else:
            pending_quizzes.append(quiz)
    
    # Calculate average score correctly
    average_score = 0
    if completed_quizzes:
        total_percentage = sum(item['percentage'] for item in completed_quizzes)
        average_score = round(total_percentage / len(completed_quizzes), 2)
    
    context = {
        'profile': profile,
        'pending_quizzes': pending_quizzes,
        'started_quizzes': started_quizzes,
        'completed_quizzes': completed_quizzes,
        'average_score': average_score,
    }
    return render(request, 'student/dashboard.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def start_quiz(request, quiz_id):
    """Start quiz attempt"""
    if request.method == 'POST':
        # AJAX request to start quiz
        quiz = get_object_or_404(Quiz, id=quiz_id)
        user = request.user
        
        # Check if already attempted
        existing_attempt = QuizAttempt.objects.filter(student=user, quiz=quiz).first()
        if existing_attempt and existing_attempt.status == 'submitted':
            return JsonResponse({'success': False, 'error': 'Already submitted'}, status=400)
        
        # Create or get attempt
        if existing_attempt:
            attempt = existing_attempt
        else:
            attempt = QuizAttempt.objects.create(
                student=user,
                quiz=quiz,
                status='in_progress',
            )
            # Calculate total marks
            total_marks = sum(q.marks for q in quiz.questions.all())
            attempt.total_marks = total_marks
            attempt.save()
        
        return JsonResponse({
            'success': True,
            'attempt_id': attempt.id,
            'duration': quiz.duration_minutes,
            'total_questions': quiz.questions.count(),
        })
    
    # GET request - return form page
    quiz = get_object_or_404(Quiz, id=quiz_id)
    return render(request, 'student/quiz_attempt.html', {'quiz': quiz})


@login_required
def quiz_attempt(request, quiz_id):
    """Display quiz attempt page"""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    user = request.user
    
    # Get or create attempt
    attempt, created = QuizAttempt.objects.get_or_create(
        student=user,
        quiz=quiz,
        defaults={'status': 'in_progress', 'total_marks': sum(q.marks for q in quiz.questions.all())}
    )
    
    if attempt.status == 'submitted':
        messages.info(request, 'You have already submitted this quiz.')
        return redirect('student-results', attempt_id=attempt.id)
    
    # Get questions
    questions = quiz.questions.all().prefetch_related('options')
    if quiz.shuffle_questions:
        import random
        questions = list(questions)
        random.shuffle(questions)
    
    # Get student's answers
    student_answers = StudentAnswer.objects.filter(attempt=attempt).values('question_id', 'selected_option_id', 'text_answer')
    answers_dict = {sa['question_id']: sa for sa in student_answers}
    
    context = {
        'quiz': quiz,
        'attempt': attempt,
        'questions': questions,
        'answers_dict': answers_dict,
    }
    return render(request, 'student/quiz_attempt.html', context)


@login_required
@require_POST
def save_answer(request, attempt_id):
    """Save student answer via AJAX"""
    attempt = get_object_or_404(QuizAttempt, id=attempt_id)
    
    if attempt.student != request.user:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)
    
    if attempt.status == 'submitted':
        return JsonResponse({'success': False, 'error': 'Quiz already submitted'}, status=400)
    
    try:
        data = json.loads(request.body)
        question_id = data.get('question_id')
        selected_option_id = data.get('selected_option_id')
        text_answer = data.get('text_answer', '')
        
        question = get_object_or_404(Question, id=question_id, quiz=attempt.quiz)
        
        # Create or update answer
        student_answer, created = StudentAnswer.objects.update_or_create(
            attempt=attempt,
            question=question,
            defaults={
                'selected_option_id': selected_option_id,
                'text_answer': text_answer if text_answer else None,
            }
        )
        
        return JsonResponse({'success': True, 'answer_id': student_answer.id})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)


@login_required
@require_POST
def submit_quiz(request, attempt_id):
    """Submit quiz and calculate score"""
    attempt = get_object_or_404(QuizAttempt, id=attempt_id)
    
    if attempt.student != request.user:
        return JsonResponse({'success': False, 'error': 'Permission denied'}, status=403)
    
    if attempt.status == 'submitted':
        return JsonResponse({'success': False, 'error': 'Already submitted'}, status=400)
    
    try:
        # Calculate score
        total_score = 0
        quiz = attempt.quiz
        
        for question in quiz.questions.all():
            student_answer = StudentAnswer.objects.filter(
                attempt=attempt,
                question=question
            ).first()
            
            if student_answer:
                if student_answer.selected_option:
                    if student_answer.selected_option.is_correct:
                        total_score += question.marks
                        student_answer.is_correct = True
                        student_answer.marks_obtained = question.marks
                    else:
                        student_answer.marks_obtained = 0
                else:
                    student_answer.marks_obtained = 0
                
                student_answer.save()
        
        # Update attempt
        attempt.score = total_score
        attempt.status = 'submitted'
        attempt.submitted_at = timezone.now()
        attempt.is_passed = (attempt.percentage_score() >= quiz.passing_score)
        attempt.save()
        
        return JsonResponse({
            'success': True,
            'score': total_score,
            'percentage': attempt.percentage_score(),
            'total_marks': attempt.total_marks,
            'is_passed': attempt.is_passed,
        })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)


@login_required
def student_results(request, attempt_id):
    """Display quiz results"""
    attempt = get_object_or_404(QuizAttempt, id=attempt_id)
    
    if attempt.student != request.user:
        messages.error(request, 'Permission denied.')
        return redirect('student-dashboard')
    
    # Get answers with question details
    answers = StudentAnswer.objects.filter(attempt=attempt).select_related('question', 'selected_option')
    
    context = {
        'attempt': attempt,
        'quiz': attempt.quiz,
        'answers': answers,
        'percentage': attempt.percentage_score(),
        'violations': attempt.violations.all(),
    }
    return render(request, 'student/results.html', context)
