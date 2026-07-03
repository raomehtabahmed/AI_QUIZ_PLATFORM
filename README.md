# QuizTech - AI Quiz Platform

A complete Django-based quiz platform with proctoring, glassmorphism design, and dark mode UI.

## Tech Stack

- **Backend**: Django 6.0 with Python
- **Frontend**: Django Templates + Tailwind CSS CDN
- **Database**: SQLite
- **Proctoring**: Vanilla JavaScript with tab/window monitoring
- **UI Design**: Glassmorphism, Dark Mode, Premium 2026 styling

## Features

### Student Features
- Dashboard with statistics and upcoming quizzes
- Timed quiz attempts with countdown timer
- Interactive question display with multiple choice, true/false, and short answer
- Proctoring monitoring (tab switch detection, window blur detection)
- Detailed results review with score breakdown
- Quiz attempt history

### Teacher Features
- Quiz creation and editing
- Dynamic question addition with multiple option types
- Quiz analytics and attempt statistics
- Quiz publishing and management
- Student performance tracking

### Admin Features
- System administration dashboard
- User management
- Platform-wide analytics
- Violation monitoring

### Proctoring Features
- Tab switch detection with auto-warning
- Window focus monitoring
- Violation logging system
- Auto-submit after 3 violations
- Developer tools prevention

## Installation & Setup

### 1. Prerequisites
- Python 3.8+
- pip
- Virtual environment

### 2. Clone & Setup

```bash
# Navigate to project
cd /Users/applemachome/Documents/AI_QUIZ_PLATFORM

# Activate virtual environment
source venv/bin/activate

# Install dependencies (already done)
# pip install django pillow

# Check system
python manage.py check
```

### 3. Database Setup

```bash
# Create migrations (already done)
python manage.py makemigrations

# Apply migrations (already done)
python manage.py migrate

# Create superuser (already created: admin/admin123)
python manage.py createsuperuser
```

### 4. Run Development Server

```bash
source venv/bin/activate
python manage.py runserver
```

Visit: `http://localhost:8000`

## Default Credentials

- **Admin**: 
  - Username: `admin`
  - Password: `admin123`
  - Access: http://localhost:8000/admin/

## Project Structure

```
AI_QUIZ_PLATFORM/
├── quiz_platform/          # Main project settings
│   ├── settings.py         # Django configuration
│   ├── urls.py             # URL routing
│   └── wsgi.py            # WSGI config
├── users/                  # User authentication app
│   ├── models.py          # UserProfile model
│   ├── views.py           # Auth views (login, register, logout)
│   ├── urls.py            # User routes
│   └── admin.py           # Admin configuration
├── quiz/                   # Quiz management app
│   ├── models.py          # Quiz, Question, QuestionOption models
│   ├── views.py           # Quiz CRUD views
│   ├── urls.py            # Quiz routes
│   └── admin.py           # Admin configuration
├── attempts/              # Quiz attempt tracking app
│   ├── models.py          # QuizAttempt, StudentAnswer models
│   ├── views.py           # Attempt views
│   ├── urls.py            # Attempt routes
│   └── admin.py           # Admin configuration
├── proctoring/            # Proctoring system app
│   ├── models.py          # ProctoringViolation model
│   ├── views.py           # Violation logging
│   ├── urls.py            # Proctoring routes
│   └── admin.py           # Admin configuration
├── static/
│   ├── js/
│   │   └── proctoring.js   # Client-side proctoring logic
│   └── css/               # Custom CSS (optional)
├── templates/
│   ├── base.html          # Base template with navbar/sidebar
│   ├── login.html         # Login page
│   ├── register.html      # Registration page
│   ├── student/
│   │   ├── dashboard.html      # Student dashboard
│   │   ├── quiz_attempt.html   # Quiz attempt interface
│   │   └── results.html        # Results page
│   ├── teacher/
│   │   ├── dashboard.html      # Teacher dashboard
│   │   └── quiz_builder.html   # Quiz creation/editing
│   └── admin/
│       └── dashboard.html      # Admin dashboard
└── manage.py              # Django management script
```

## URL Routes

### Authentication
- `GET/POST /login/` - Student/Teacher login
- `GET/POST /register/` - User registration
- `GET /logout/` - User logout
- `GET /dashboard/` - Role-based dashboard redirect

### Student Routes
- `GET /attempt/student/` - Student dashboard
- `GET/POST /attempt/start/<quiz_id>/` - Start quiz
- `GET /attempt/<quiz_id>/attempt/` - Quiz attempt page
- `POST /attempt/<attempt_id>/save-answer/` - Save answer (AJAX)
- `POST /attempt/<attempt_id>/submit/` - Submit quiz (AJAX)
- `GET /attempt/<attempt_id>/results/` - View results

### Teacher Routes
- `GET /quiz/teacher/` - Teacher dashboard
- `GET/POST /quiz/create/` - Create quiz
- `GET/POST /quiz/<quiz_id>/edit/` - Edit quiz
- `POST /quiz/question/add/<quiz_id>/` - Add question (AJAX)
- `POST /quiz/option/add/<question_id>/` - Add option (AJAX)
- `POST /quiz/<quiz_id>/publish/` - Publish quiz
- `GET /quiz/<quiz_id>/delete/` - Delete quiz
- `GET /quiz/<quiz_id>/results/` - View quiz results

### Admin Routes
- `GET /quiz/admin/` - Admin dashboard

### Proctoring Routes
- `POST /proctoring/log-violation/` - Log violation (AJAX)
- `GET /proctoring/logs/<attempt_id>/` - Get violation logs

## Models

### UserProfile
- Extends Django User model
- Fields: role (student/teacher/admin), roll_no, department
- Used for role-based access control

### Quiz
- Title, description, duration
- Created by teacher (ForeignKey to User)
- Publishing status, passing score
- Settings: shuffle questions, allow review

### Question
- Belongs to Quiz
- Types: Multiple Choice, True/False, Short Answer
- Marks per question
- Optional image support

### QuestionOption
- Multiple options per question
- Mark one as correct answer
- Ordering support

### QuizAttempt
- Links Student to Quiz
- Tracks: start time, submission time, score, status
- Violation count, auto-submit flag
- Unique together: (student, quiz)

### StudentAnswer
- Links student's answer to question
- Tracks: selected option, text answer (for descriptive)
- Marks obtained, correctness
- Answered timestamp

### ProctoringViolation
- Logs violations per attempt
- Types: tab switch, window blur, fullscreen exit, unusual activity
- IP address tracking, timestamps

## API Endpoints

All endpoints require CSRF token and authentication.

### Quiz Endpoints
```
POST /quiz/question/add/<quiz_id>/
Content-Type: application/json
Body: {
    "question_text": "string",
    "question_type": "mcq|truefalse|short",
    "marks": number
}
Response: { "success": true, "question_id": number }

POST /quiz/option/add/<question_id>/
Content-Type: application/json
Body: {
    "option_text": "string",
    "is_correct": boolean
}
Response: { "success": true, "option_id": number }
```

### Attempt Endpoints
```
POST /attempt/<attempt_id>/save-answer/
Content-Type: application/json
Body: {
    "question_id": number,
    "selected_option_id": number,
    "text_answer": "string"
}
Response: { "success": true, "answer_id": number }

POST /attempt/<attempt_id>/submit/
Response: {
    "success": true,
    "score": number,
    "percentage": number,
    "total_marks": number,
    "is_passed": boolean
}
```

### Proctoring Endpoint
```
POST /proctoring/log-violation/
Content-Type: application/json
Body: {
    "attempt_id": number,
    "violation_type": "tab_switch|window_blur|full_screen|unusual_activity",
    "description": "string"
}
Response: {
    "success": true,
    "violation_count": number,
    "auto_submitted": boolean
}
```

## Color Palette

- **Navy (Primary)**: #0a0f1e, #0f1629, #1a1f3a
- **Blue (Accent)**: #3b82f6
- **Purple (Secondary)**: #7c3aed
- **Green (Success)**: #22c55e
- **Red (Danger)**: #ef4444
- **White (Text)**: #f3f4f6

## Fonts

- **Headings**: Syne (Google Fonts)
- **Body**: Inter (Google Fonts)

## Client-Side Proctoring

The `static/js/proctoring.js` provides:

### Monitoring Features
- Tab visibility changes (document.hidden API)
- Window focus detection (blur/focus events)
- Fullscreen state tracking
- Right-click prevention
- Developer tools blocking (F12, Ctrl+Shift+I, etc.)
- Keyboard shortcut interception

### Violation Logic
- Each violation is logged to server via AJAX
- Violations are accumulated per attempt
- Auto-submit triggered at 3+ violations
- Client-side and server-side validation

### User Feedback
- Toast notifications for violations
- Warning messages with violation count
- Fullscreen modal for fatal violations
- Smooth animations for alerts

## Security Features

- CSRF protection on all forms
- Django authentication required
- Role-based access control
- Server-side validation for all inputs
- Violation tracking and logging
- IP address logging for violations
- Secure session management
- Development tools prevention

## Development Notes

### Adding Questions Dynamically
Currently implemented with AJAX POST to `/quiz/question/add/<quiz_id>/`. The JavaScript modal in quiz_builder.html handles the UI.

### Quiz Attempt Flow
1. Student clicks "Start Quiz"
2. AJAX call creates QuizAttempt
3. Page displays questions with timer
4. Proctoring.js monitors behavior
5. Student submits answers (saved via AJAX)
6. Final submission calculates score
7. Redirect to results page

### Proctoring Implementation
- Client-side JS monitors and logs violations
- Each violation triggers POST to `/proctoring/log-violation/`
- Server increments violation count
- At 3 violations, auto-submit triggered
- Violation logs available in admin panel

## Next Steps / Production Deployment

1. Replace SQLite with PostgreSQL
2. Hide secret key in environment variables
3. Set DEBUG = False
4. Configure allowed hosts
5. Set up proper email backend
6. Add rate limiting
7. Implement file upload security
8. Add logging system
9. Deploy to production server
10. Set up SSL certificates
11. Configure static files CDN
12. Add caching layer

## Support

For issues or questions, check the Django documentation at https://docs.djangoproject.com/
