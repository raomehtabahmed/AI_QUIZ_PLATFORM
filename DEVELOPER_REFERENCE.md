# 🎓 QuizTech - Developer Reference Guide

## Table of Contents
- [Quick Reference](#quick-reference)
- [Environment Setup](#environment-setup)
- [Command Reference](#command-reference)
- [File Structure Guide](#file-structure-guide)
- [Common Tasks](#common-tasks)
- [Debugging Tips](#debugging-tips)

---

## Quick Reference

### Core URLs
```
📍 Application Root:  http://localhost:8000/
📍 Admin Panel:       http://localhost:8000/admin/
📍 Student Dashboard: http://localhost:8000/student/dashboard/
📍 Teacher Dashboard: http://localhost:8000/teacher/dashboard/
📍 Admin Dashboard:   http://localhost:8000/admin/dashboard/
```

### Default Test Credentials
```
👤 Student:  john_doe / password123
👤 Teacher:  dr_wilson / password123
👤 Admin:    admin / admin123
```

### Django Settings
```python
# settings.py key configurations
DEBUG = True                          # Development mode
SECRET_KEY = 'your-secret-key'        # Change in production
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3'}}
INSTALLED_APPS = ['users', 'quiz', 'attempts', 'proctoring']
MIDDLEWARE = [CSRF, Session, Auth, ...]
```

### Key File Locations
```
├── quiz_platform/
│   ├── settings.py       ← Django settings
│   ├── urls.py           ← Main URL routing
│   └── wsgi.py           ← Production WSGI
│
├── users/views.py        ← Authentication
├── quiz/views.py         ← Quiz CRUD
├── attempts/views.py     ← Quiz attempts
├── proctoring/views.py   ← Violation logging
│
├── templates/base.html   ← Main layout
└── static/js/
    └── proctoring.js     ← Proctoring monitoring
```

---

## Environment Setup

### 1. Python Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows PowerShell)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1

# Activate (Windows CMD)
venv\Scripts\activate.bat

# Activate (macOS/Linux)
source venv/bin/activate

# Verify activation (should show (venv) prefix)
python --version
```

### 2. Install Dependencies

```bash
# From requirements.txt
pip install -r requirements.txt

# Or install individually:
pip install django==6.0
pip install pillow
pip install django-cors-headers  # for production
```

### 3. Database Setup

```bash
# Create migrations from model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser

# Load sample data (if available)
python manage.py shell < sample_data.py
```

### 4. Run Development Server

```bash
# Start server on default port 8000
python manage.py runserver

# Start on custom port
python manage.py runserver 8080

# Make server accessible from other machines
python manage.py runserver 0.0.0.0:8000
```

---

## Command Reference

### Essential Django Commands

```bash
# ═══ Database & Migrations ═══
python manage.py migrate                 # Apply pending migrations
python manage.py makemigrations [app]    # Create migration files
python manage.py migrate [app] [number]  # Migrate to specific version
python manage.py migrate [app] zero      # Rollback all migrations
python manage.py showmigrations          # List all migrations

# ═══ User & Admin ═══
python manage.py createsuperuser         # Create admin user
python manage.py changepassword [user]   # Change user password
python manage.py shell                   # Python interactive shell

# ═══ Testing & Debugging ═══
python manage.py check                   # Check for errors
python manage.py test [app]              # Run test suite
python manage.py test [app].[TestClass]  # Run specific test

# ═══ Static Files ═══
python manage.py collectstatic           # Collect static files
python manage.py findstatic [file]       # Find static files

# ═══ Deployment ═══
python manage.py dumpdata > backup.json  # Export database
python manage.py loaddata backup.json    # Import database
```

### Django Shell Commands

```bash
# Start shell
python manage.py shell

# ═══ Inside shell ═══

# Import models
from users.models import User, UserProfile
from quiz.models import Quiz, Question, QuestionOption
from attempts.models import Attempt, Answer
from proctoring.models import Violation

# Query users
User.objects.all()                        # All users
User.objects.filter(username='john_doe') # Specific user
user = User.objects.get(id=1)            # Get by ID

# Create user
user = User.objects.create_user(
    username='testuser',
    email='test@example.com',
    password='pass123'
)

# Create user profile
profile = UserProfile.objects.create(
    user=user,
    role='student',
    roll_no='CS-21-001'
)

# Query quizzes
Quiz.objects.all()
Quiz.objects.filter(status='published')
quiz = Quiz.objects.get(id=1)

# Get quiz statistics
quiz.attempt_set.all().count()            # Total attempts
quiz.question_set.all().count()           # Total questions

# Calculate average score for a quiz
from django.db.models import Avg
avg = quiz.attempt_set.aggregate(Avg('score'))['score__avg']

# Get violations for an attempt
attempt = Attempt.objects.get(id=1)
violations = Violation.objects.filter(attempt=attempt)
violations.count()                        # Total violations
```

### Git Commands (if version controlled)

```bash
# Initialize repository
git init
git add .
git commit -m "Initial commit"

# Check status
git status

# View changes
git diff

# Commit changes
git add [files]
git commit -m "Descriptive message"

# Push to remote
git push origin main
```

---

## File Structure Guide

### App: `users/`
**Purpose**: User management and authentication

```
users/
├── models.py
│   ├── User (custom user model)
│   └── UserProfile (role, department, roll_no)
│
├── views.py
│   ├── login_view()       → POST login form
│   ├── register_view()    → GET/POST registration
│   ├── logout_view()      → Logout and redirect
│   └── profile_view()     → Display user profile
│
├── urls.py
│   ├── /user/login/
│   ├── /user/register/
│   ├── /user/logout/
│   └── /user/profile/
│
├── admin.py               → Admin interface config
├── forms.py               → Form definitions
└── migrations/            → Database migrations
```

### App: `quiz/`
**Purpose**: Quiz creation and management

```
quiz/
├── models.py
│   ├── Quiz (title, duration, passing_score, etc.)
│   ├── Question (question text, marks, type)
│   ├── QuestionOption (option text, is_correct)
│   └── Methods: get_total_marks(), is_published()
│
├── views.py
│   ├── quiz_list_view()              → List all quizzes
│   ├── create_quiz_view()            → Create new quiz
│   ├── edit_quiz_view()              → Edit existing quiz
│   ├── delete_quiz_view()            → Delete quiz
│   ├── add_question_view()           → AJAX add question
│   ├── delete_question_view()        → AJAX delete question
│   ├── publish_quiz_view()           → Publish quiz
│   ├── teacher_quiz_dashboard()      → Teacher's quizzes
│   └── quiz_results_analytics()      → Quiz statistics
│
├── urls.py
│   ├── /quiz/list/
│   ├── /quiz/create/
│   ├── /quiz/edit/<id>/
│   ├── /quiz/add_question/
│   ├── /quiz/delete_question/<id>/
│   ├── /quiz/publish/<id>/
│   └── /quiz/<id>/results/
│
├── admin.py               → Admin interface
├── forms.py               → Form validation
├── templatetags/          → Custom template filters
│   └── quiz_filters.py
└── migrations/            → Database migrations
```

### App: `attempts/`
**Purpose**: Quiz attempts and answer tracking

```
attempts/
├── models.py
│   ├── Attempt (user, quiz, start_time, status, score)
│   ├── Answer (attempt, question, answer_text)
│   └── Methods: calculate_score(), is_active(), time_remaining()
│
├── views.py
│   ├── start_quiz_view()             → Start quiz
│   ├── quiz_attempt_view()           → Display quiz page
│   ├── save_answer_view()            → AJAX save answer
│   ├── submit_quiz_view()            → AJAX submit quiz
│   ├── results_view()                → Display results
│   ├── attempt_history_view()        → Student's attempts
│   └── calculate_attempt_score()     → Helper function
│
├── urls.py
│   ├── /attempt/start/<quiz_id>/
│   ├── /attempt/<id>/
│   ├── /attempt/save_answer/
│   ├── /attempt/submit_quiz/
│   ├── /attempt/results/<id>/
│   └── /attempt/history/
│
├── admin.py               → Admin interface
└── migrations/            → Database migrations
```

### App: `proctoring/`
**Purpose**: Exam proctoring and violation monitoring

```
proctoring/
├── models.py
│   ├── Violation (attempt, violation_type, detected_at, ip_address)
│   └── Methods: get_violation_description()
│
├── views.py
│   ├── log_violation_view()          → AJAX log violation
│   ├── get_violation_count_view()    → AJAX get count
│   └── violations_list_view()        → Admin violations list
│
├── urls.py
│   ├── /proctoring/log_violation/
│   ├── /proctoring/violation_count/<attempt_id>/
│   └── /proctoring/violations/
│
├── admin.py               → Admin interface
└── migrations/            → Database migrations

static/js/proctoring.js    ← Frontend monitoring script
├── initProctoring()
├── detectTabSwitch()
├── detectWindowBlur()
├── blockDevTools()
├── preventRightClick()
└── sendViolation()
```

### Templates Structure
```
templates/
├── base.html              ← Main layout (navigation, sidebar)
│
├── login.html             ← Login page
├── register.html          ← Registration page
├── onboarding.html        ← Onboarding page (optional)
│
├── student/
│   ├── dashboard.html     ← Student dashboard
│   ├── quiz_attempt.html  ← Quiz taking interface
│   └── results.html       ← Quiz results page
│
├── teacher/
│   ├── dashboard.html     ← Teacher dashboard
│   ├── quiz_builder.html  ← Quiz creation interface
│   └── quiz_results.html  ← Quiz analytics page
│
└── admin/
    └── dashboard.html     ← Admin dashboard
```

### Static Files
```
static/
├── css/
│   ├── style.css          ← Main stylesheet
│   └── tailwind.css       ← Tailwind CSS (if local)
│
├── js/
│   ├── main.js            ← Main JavaScript
│   ├── proctoring.js      ← Proctoring monitoring
│   ├── timer.js           ← Quiz timer logic
│   └── ajax.js            ← AJAX utilities
│
└── img/
    ├── logo.png
    └── icons/
```

---

## Common Tasks

### Adding a New Feature

#### 1. Create Model
```python
# quiz/models.py
class QuizCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
```

#### 2. Create Migration
```bash
python manage.py makemigrations
python manage.py migrate
```

#### 3. Register in Admin
```python
# quiz/admin.py
from django.contrib import admin
from .models import QuizCategory

@admin.register(QuizCategory)
class QuizCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
```

#### 4. Create View
```python
# quiz/views.py
from django.shortcuts import render
from .models import QuizCategory

def category_list_view(request):
    categories = QuizCategory.objects.all()
    return render(request, 'quiz/category_list.html', 
                  {'categories': categories})
```

#### 5. Create URL
```python
# quiz/urls.py
from . import views

urlpatterns = [
    path('categories/', views.category_list_view, name='category_list'),
]
```

#### 6. Create Template
```html
<!-- templates/quiz/category_list.html -->
{% extends "base.html" %}

{% block content %}
<div class="categories">
    {% for category in categories %}
        <div class="category-card">
            <h3>{{ category.name }}</h3>
            <p>{{ category.description }}</p>
        </div>
    {% endfor %}
</div>
{% endblock %}
```

### Debugging Issues

#### 1. Check Django Logs
```bash
python manage.py runserver --verbosity 3
# Shows detailed output including SQL queries
```

#### 2. Database Query Inspection
```python
# In django shell
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as queries:
    users = User.objects.all()
    for query in queries:
        print(query['sql'])
```

#### 3. Template Variable Debug
```html
<!-- In template -->
{{ variable|default:"NOT SET" }}
{% debug %}  <!-- Shows all context variables -->
```

#### 4. JavaScript Console
```javascript
// Check browser console (F12)
console.log('Debug message');
console.error('Error message');
console.table(data);  // Display as table
```

### Performance Optimization

#### 1. Optimize Queries
```python
# ❌ Bad (N+1 problem)
for attempt in Attempt.objects.all():
    print(attempt.user.username)  # Extra query per row!

# ✅ Good (Single query with JOIN)
for attempt in Attempt.objects.select_related('user'):
    print(attempt.user.username)  # No extra queries
```

#### 2. Add Indexes
```python
# models.py
class Attempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    
    class Meta:
        indexes = [
            models.Index(fields=['user', 'quiz']),
            models.Index(fields=['status']),
        ]
```

#### 3. Cache Results
```python
from django.views.decorators.cache import cache_page
from django.core.cache import cache

@cache_page(60 * 5)  # Cache for 5 minutes
def quiz_list_view(request):
    quizzes = Quiz.objects.filter(status='published')
    return render(request, 'quiz/list.html', {'quizzes': quizzes})

# Or manual caching
def get_quiz_stats(quiz_id):
    cache_key = f'quiz_{quiz_id}_stats'
    stats = cache.get(cache_key)
    
    if stats is None:
        stats = calculate_stats(quiz_id)
        cache.set(cache_key, stats, 60 * 30)  # Cache for 30 minutes
    
    return stats
```

---

## Debugging Tips

### 1. Enable Django Debug Toolbar (Development)
```bash
pip install django-debug-toolbar
```

### 2. Check Server Logs
```bash
# In terminal running server
# Look for errors and exceptions

# Or check Django logs file (if configured)
tail -f logs/django.log
```

### 3. Database Issues
```python
# Check if table exists
from django.db import connection
with connection.cursor() as cursor:
    cursor.execute("SELECT * FROM users_user LIMIT 1")
    print(cursor.fetchone())

# Reset migrations (DEVELOPMENT ONLY!)
python manage.py migrate users zero
python manage.py migrate
```

### 4. Authentication Issues
```python
# In shell
from django.contrib.auth import authenticate
user = authenticate(username='john_doe', password='password123')
if user is not None:
    print("Authentication successful")
else:
    print("Authentication failed")
```

### 5. Template Loading Issues
```python
# Check template locations
from django.template.loader import get_template
template = get_template('base.html')  # Will throw error if not found
```

### 6. Static Files Issues
```bash
# Collect static files
python manage.py collectstatic --noinput

# Find static file location
python manage.py findstatic css/style.css

# Force recompile
python manage.py collectstatic --noinput --clear
```

### 7. Form Validation Issues
```python
# In view/shell
form = QuizForm(data=request.POST)
if form.is_valid():
    print("Form is valid")
else:
    print(form.errors)  # Shows validation errors
    for field, errors in form.errors.items():
        print(f"{field}: {errors}")
```

---

## Security Checklist

### Before Production
- [ ] Set `DEBUG = False` in settings
- [ ] Change `SECRET_KEY` to random string
- [ ] Add domain to `ALLOWED_HOSTS`
- [ ] Set `SECURE_SSL_REDIRECT = True`
- [ ] Use PostgreSQL instead of SQLite
- [ ] Configure CSRF settings
- [ ] Add password validators
- [ ] Enable HTTPS/SSL
- [ ] Set up secure cookies
- [ ] Configure CORS properly
- [ ] Use environment variables for secrets
- [ ] Run security checks:
  ```bash
  python manage.py check --deploy
  ```

---

## Support Resources

**Django Documentation**: https://docs.djangoproject.com/
**Tailwind CSS**: https://tailwindcss.com/docs
**SQLite Docs**: https://www.sqlite.org/docs.html
**Python Guide**: https://docs.python.org/3/

**Project Location**: `s:\NIKKA_Don\AI_QUIZ_PLATFORM`

---

**Last Updated**: May 11, 2026
**Version**: 1.0.0
