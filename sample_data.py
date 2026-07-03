"""
Sample data creation script for QuizTech
Run with: python manage.py shell < sample_data.py
"""

from django.contrib.auth.models import User
from users.models import UserProfile
from quiz.models import Quiz, Question, QuestionOption
from attempts.models import QuizAttempt, StudentAnswer
from datetime import timedelta
from django.utils import timezone

# Clear existing data
print("Creating sample data...")

# Create test users
print("Creating users...")

# Student users
student1_user = User.objects.create_user(
    username='john_doe',
    email='john@example.com',
    password='password123',
    first_name='John',
    last_name='Doe'
)
UserProfile.objects.create(
    user=student1_user,
    role='student',
    roll_no='CS-21-001',
    department='Computer Science'
)

student2_user = User.objects.create_user(
    username='jane_smith',
    email='jane@example.com',
    password='password123',
    first_name='Jane',
    last_name='Smith'
)
UserProfile.objects.create(
    user=student2_user,
    role='student',
    roll_no='CS-21-002',
    department='Computer Science'
)

# Teacher user
teacher_user = User.objects.create_user(
    username='dr_wilson',
    email='dr.wilson@example.com',
    password='password123',
    first_name='Dr.',
    last_name='Wilson'
)
UserProfile.objects.create(
    user=teacher_user,
    role='teacher',
    department='Computer Science'
)

print(f"✓ Created 2 students and 1 teacher")

# Create quizzes
print("Creating quizzes...")

# Quiz 1: Introduction to Python
quiz1 = Quiz.objects.create(
    title='Introduction to Python',
    description='Basic concepts of Python programming language including variables, data types, and control flow.',
    created_by=teacher_user,
    duration_minutes=45,
    passing_score=60,
    is_published=True,
    shuffle_questions=True,
    allow_review=True,
)

# Add questions to Quiz 1
questions_data_1 = [
    {
        'text': 'What is the correct syntax to create a variable in Python?',
        'type': 'mcq',
        'marks': 1,
        'options': [
            ('x = 5', True),
            ('define x = 5', False),
            ('var x = 5', False),
            ('x := 5', False),
        ]
    },
    {
        'text': 'Which of the following is a mutable data type in Python?',
        'type': 'mcq',
        'marks': 1,
        'options': [
            ('tuple', False),
            ('list', True),
            ('string', False),
            ('frozenset', False),
        ]
    },
    {
        'text': 'Python is a compiled language.',
        'type': 'truefalse',
        'marks': 1,
        'options': [
            ('True', False),
            ('False', True),
        ]
    },
    {
        'text': 'What is the output of: print(2 ** 3)?',
        'type': 'mcq',
        'marks': 2,
        'options': [
            ('5', False),
            ('8', True),
            ('6', False),
            ('9', False),
        ]
    },
]

for idx, q_data in enumerate(questions_data_1, 1):
    q = Question.objects.create(
        quiz=quiz1,
        question_text=q_data['text'],
        question_type=q_data['type'],
        marks=q_data['marks'],
        order=idx,
    )
    for opt_idx, (option_text, is_correct) in enumerate(q_data['options'], 1):
        QuestionOption.objects.create(
            question=q,
            option_text=option_text,
            is_correct=is_correct,
            order=opt_idx,
        )

quiz1.total_questions = len(questions_data_1)
quiz1.save()

print(f"✓ Created Quiz 1: '{quiz1.title}' with {len(questions_data_1)} questions")

# Quiz 2: Django Web Framework
quiz2 = Quiz.objects.create(
    title='Django Web Framework',
    description='Advanced concepts in Django including ORM, views, URLs, and authentication.',
    created_by=teacher_user,
    duration_minutes=60,
    passing_score=65,
    is_published=True,
    shuffle_questions=False,
    allow_review=True,
)

questions_data_2 = [
    {
        'text': 'What does ORM stand for in Django?',
        'type': 'mcq',
        'marks': 1,
        'options': [
            ('Object Relational Mapping', True),
            ('Object Resource Management', False),
            ('Organization Relation Model', False),
            ('Open Relational Module', False),
        ]
    },
    {
        'text': 'Which file is used to define database models in Django?',
        'type': 'mcq',
        'marks': 2,
        'options': [
            ('urls.py', False),
            ('views.py', False),
            ('models.py', True),
            ('settings.py', False),
        ]
    },
]

for idx, q_data in enumerate(questions_data_2, 1):
    q = Question.objects.create(
        quiz=quiz2,
        question_text=q_data['text'],
        question_type=q_data['type'],
        marks=q_data['marks'],
        order=idx,
    )
    for opt_idx, (option_text, is_correct) in enumerate(q_data['options'], 1):
        QuestionOption.objects.create(
            question=q,
            option_text=option_text,
            is_correct=is_correct,
            order=opt_idx,
        )

quiz2.total_questions = len(questions_data_2)
quiz2.save()

print(f"✓ Created Quiz 2: '{quiz2.title}' with {len(questions_data_2)} questions")

# Create sample quiz attempts
print("Creating sample quiz attempts...")

# Create attempt for student 1 - Quiz 1 (passed)
attempt1 = QuizAttempt.objects.create(
    student=student1_user,
    quiz=quiz1,
    status='submitted',
    score=7,
    total_marks=5,
    is_passed=True,
    started_at=timezone.now() - timedelta(hours=2),
    submitted_at=timezone.now() - timedelta(hours=1, minutes=50),
)

# Create attempt for student 2 - Quiz 1 (failed)
attempt2 = QuizAttempt.objects.create(
    student=student2_user,
    quiz=quiz1,
    status='submitted',
    score=4,
    total_marks=5,
    is_passed=False,
    started_at=timezone.now() - timedelta(days=1),
    submitted_at=timezone.now() - timedelta(days=1, minutes=30),
)

print(f"✓ Created 2 quiz attempts")

print("\n" + "="*50)
print("✅ Sample data created successfully!")
print("="*50)
print("\nTest Credentials:")
print("-" * 50)
print("\n📚 Student Accounts:")
print("  1. Username: john_doe")
print("     Password: password123")
print("     Role: Student")
print("\n  2. Username: jane_smith")
print("     Password: password123")
print("     Role: Student")
print("\n👨‍🏫 Teacher Account:")
print("  Username: dr_wilson")
print("  Password: password123")
print("  Role: Teacher")
print("\n⚙️ Admin Account:")
print("  Username: admin")
print("  Password: admin123")
print("  Access: /admin/")
print("\n" + "="*50)
print("\nStarting Server:")
print("  python manage.py runserver")
print("  Visit: http://localhost:8000")
print("="*50)
