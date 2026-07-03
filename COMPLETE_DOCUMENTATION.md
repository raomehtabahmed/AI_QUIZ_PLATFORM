# 🎓 QuizTech - Complete AI Quiz Platform Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [Architecture & Design](#architecture--design)
3. [System Workflows](#system-workflows)
4. [Module Documentation](#module-documentation)
5. [API Reference](#api-reference)
6. [Database Schema](#database-schema)
7. [Installation & Deployment](#installation--deployment)
8. [Feature Guide](#feature-guide)
9. [Troubleshooting](#troubleshooting)

---

## Project Overview

### What is QuizTech?

QuizTech is a modern, Django-based online examination platform designed for educational institutions. It provides a secure, proctored environment for students to take quizzes while teachers can create, manage, and analyze assessments.

### Key Features

| Feature | Description |
|---------|-------------|
| **Quiz Creation** | Teachers can create dynamic quizzes with multiple question types |
| **Proctoring System** | Real-time monitoring (tab switching, window focus, developer tools detection) |
| **Live Countdown Timer** | Visual feedback with color changes as time runs out |
| **Auto-Submission** | Automatic quiz submission after 3 proctoring violations |
| **Detailed Analytics** | Score breakdown, attempt history, performance tracking |
| **Dark Mode UI** | Premium glassmorphism design with Tailwind CSS |
| **Role-Based Access** | Student, Teacher, and Admin roles with specific permissions |

### Technology Stack

```
Frontend:  Django Templates + Tailwind CSS + Vanilla JavaScript
Backend:   Django 6.0 + Python 3.8+
Database:  SQLite (Development) / PostgreSQL (Production)
Server:    Gunicorn + Nginx (Production)
Security:  Django CSRF, Session Auth, Proctoring JS
```

---

## Architecture & Design

### High-Level System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         Frontend Layer                               │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐  │
│  │  Student Portal  │  │  Teacher Portal  │  │   Admin Panel    │  │
│  │   Dashboard      │  │  Quiz Builder    │  │  User Manager    │  │
│  │   Quiz Attempt   │  │  Analytics       │  │  Analytics       │  │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘  │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                    HTTP/AJAX Requests & Responses
                                 │
┌────────────────────────────────▼────────────────────────────────────┐
│                      Django Application Layer                       │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  URL Router (urls.py)                                         │  │
│  │  ├── /                                                        │  │
│  │  ├── /admin                                                  │  │
│  │  ├── /quiz/                    [quiz app]                    │  │
│  │  ├── /attempt/                 [attempts app]                │  │
│  │  ├── /proctoring/              [proctoring app]              │  │
│  │  └── /user/                    [users app]                   │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  View Layer (views.py)                                        │  │
│  │  ├── Authentication Views (Login, Register, Logout)          │  │
│  │  ├── Dashboard Views (Student, Teacher, Admin)               │  │
│  │  ├── Quiz CRUD Views (Create, Read, Update, Delete)          │  │
│  │  ├── Attempt Views (Start, Save, Submit)                     │  │
│  │  ├── Proctoring Views (Log Violations, Track Session)        │  │
│  │  └── API Views (AJAX endpoints)                              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  Models (models.py)                                           │  │
│  │  ├── User (Custom - with role field)                         │  │
│  │  ├── Quiz (title, duration, passing_score)                   │  │
│  │  ├── Question (quiz_fk, question_text, marks)                │  │
│  │  ├── QuestionOption (question_fk, option_text, is_correct)   │  │
│  │  ├── Attempt (user_fk, quiz_fk, start_time, status)          │  │
│  │  ├── Answer (attempt_fk, question_fk, answer_text)           │  │
│  │  └── Violation (attempt_fk, violation_type, timestamp)        │  │
│  └──────────────────────────────────────────────────────────────┘  │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
                            Database Query
                                 │
┌────────────────────────────────▼────────────────────────────────────┐
│                      Database Layer (SQLite)                        │
│  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────────────┐   │
│  │ users  │ │ quizzes│ │ q_opts │ │attempts│ │   violations   │   │
│  └────────┘ └────────┘ └────────┘ └────────┘ └────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘
```

### Application Layer Structure

```
quiz_platform/          # Project configuration
├── settings.py         # Django settings, installed apps, middleware
├── urls.py             # Root URL configuration
├── asgi.py             # ASGI application (deployment)
└── wsgi.py             # WSGI application (deployment)

users/                  # User management & authentication
├── models.py           # User model with role field
├── views.py            # Auth views (login, register, logout)
├── urls.py             # User-related URLs
├── admin.py            # Django admin configuration
└── migrations/         # Database migrations

quiz/                   # Quiz creation & management
├── models.py           # Quiz, Question, QuestionOption models
├── views.py            # Quiz CRUD views, quiz builder
├── urls.py             # Quiz-related URLs
├── admin.py            # Admin interface for quizzes
└── migrations/         # Database migrations

attempts/               # Quiz attempts & answer tracking
├── models.py           # Attempt, Answer models
├── views.py            # Attempt views (start, save, submit)
├── urls.py             # Attempt-related URLs
├── admin.py            # Admin interface for attempts
└── migrations/         # Database migrations

proctoring/             # Exam proctoring & monitoring
├── models.py           # Violation model
├── views.py            # Violation logging views
├── urls.py             # Proctoring API endpoints
├── admin.py            # Admin interface for violations
└── migrations/         # Database migrations

templates/              # HTML templates
├── base.html           # Base template with navigation
├── login.html          # Login page
├── register.html       # Registration page
├── student/            # Student templates
├── teacher/            # Teacher templates
└── admin/              # Admin templates

static/                 # Static files
├── css/                # CSS stylesheets
├── js/                 # JavaScript files
│   └── proctoring.js   # Proctoring monitoring script
└── img/                # Images and icons
```

---

## System Workflows

### 1. Student Quiz Attempt Workflow

```
START
  │
  ├─► Student logs in
  │   └─► Authenticated session created
  │
  ├─► Student views dashboard
  │   └─► Displays available quizzes
  │
  ├─► Student clicks "Start Quiz"
  │   │
  │   ├─► System checks quiz availability
  │   ├─► Creates new Attempt record
  │   ├─► Sets attempt_status = "in_progress"
  │   └─► Loads quiz_attempt.html page
  │
  ├─► Quiz Attempt Page Loads
  │   │
  │   ├─► JavaScript initializes:
  │   │   ├─► Countdown timer (from quiz.duration)
  │   │   ├─► Proctoring monitor
  │   │   └─► Auto-save mechanism (every 10 seconds)
  │   │
  │   ├─► Display current question
  │   │   ├─► Question text
  │   │   ├─► Options (radio buttons)
  │   │   └─► Marks value
  │   │
  │   └─► Show question navigator
  │       └─► Grid showing all questions with status
  │
  ├─► Student takes quiz
  │   │
  │   ├─► Selects answer for question
  │   │   │
  │   │   └─► AJAX POST to /attempt/save_answer/
  │   │       │
  │   │       ├─► Backend receives answer data
  │   │       ├─► Validates attempt still active
  │   │       ├─► Creates/updates Answer record
  │   │       └─► Returns success response
  │   │
  │   ├─► Navigates between questions
  │   │   └─► Current answer auto-saved before navigation
  │   │
  │   ├─► PROCTORING MONITORING ACTIVE:
  │   │   │
  │   │   ├─► Tab Switch Detection
  │   │   │   ├─► User switches to another tab
  │   │   │   ├─► JavaScript detects (document.hidden property)
  │   │   │   ├─► Warning banner appears
  │   │   │   └─► AJAX POST violation log
  │   │   │
  │   │   ├─► Window Blur Detection
  │   │   │   ├─► User clicks outside window/browser loses focus
  │   │   │   ├─► blur event triggered
  │   │   │   ├─► Warning modal displays
  │   │   │   └─► AJAX POST violation log
  │   │   │
  │   │   ├─► Developer Tools Detection
  │   │   │   ├─► F12 / Ctrl+Shift+I / Ctrl+Shift+C pressed
  │   │   │   ├─► console blocked / page redirects
  │   │   │   └─► AJAX POST violation log
  │   │   │
  │   │   └─► Violation Count Check
  │   │       ├─► Backend increments violation count
  │   │       ├─► If count == 3:
  │   │       │   ├─► Set attempt_status = "auto_submitted"
  │   │       │   ├─► Calculate final score
  │   │       │   └─► Redirect to results page
  │   │       │
  │   │       └─► Else: Continue quiz attempt
  │   │
  │   └─► Timer updates every second
  │       ├─► If time > 5 min: Green countdown
  │       ├─► If 2 min < time ≤ 5 min: Yellow countdown
  │       └─► If time ≤ 2 min: Red countdown
  │
  ├─► Quiz Time Expires OR Student Submits
  │   │
  │   ├─► If Manual Submit:
  │   │   │
  │   │   ├─► Confirmation modal appears
  │   │   ├─► Student confirms submission
  │   │   │
  │   │   └─► AJAX POST to /attempt/submit_quiz/
  │   │       │
  │   │       ├─► Backend:
  │   │       │   ├─► Validates attempt is still active
  │   │       │   ├─► Calculates final score
  │   │       │   │   └─► Score = (correct_answers_count / total_questions) * 100
  │   │       │   ├─► Determines pass/fail (score >= passing_score)
  │   │       │   ├─► Sets attempt_status = "submitted"
  │   │       │   ├─► Records end_time
  │   │       │   └─► Returns results data
  │   │       │
  │   │       └─► Frontend redirects to results page
  │   │
  │   ├─► If Time Expires:
  │   │   │
  │   │   └─► JavaScript auto-triggers submit
  │   │       └─► Same submission flow as above
  │   │
  │   └─► If 3 Violations:
  │       └─► Already handled in proctoring section
  │
  ├─► Results Page Displayed
  │   │
  │   ├─► Shows score (current/total)
  │   ├─► Pass/Fail status with visual indicators
  │   ├─► Question review section
  │   │   ├─► Each question displayed with:
  │   │   │   ├─► Student's answer
  │   │   │   ├─► Correct answer (if enabled)
  │   │   │   ├─► Marks earned
  │   │   │   └─► Explanation (if provided)
  │   │   │
  │   │   └─► Only shown if review allowed
  │   │
  │   ├─► Violation summary
  │   ├─► Time spent
  │   ├─► Submission timestamp
  │   └─► Back to dashboard button
  │
  └─► END

Parallel Process - Proctoring Violation
────────────────────────────────────────
  │
  ├─► Violation Event Detected
  │   │
  │   └─► JavaScript sends AJAX POST to /proctoring/log_violation/
  │       │
  │       ├─► Backend receives:
  │       │   ├─► violation_type (tab_switch, window_blur, dev_tools, etc.)
  │       │   ├─► attempt_id
  │       │   ├─► ip_address
  │       │   └─► timestamp
  │       │
  │       ├─► Creates Violation record in database
  │       ├─► Retrieves violation_count for this attempt
  │       │
  │       └─► Response: { success: true, violation_count: X }
  │
  └─► Frontend updates violation counter
      ├─► If count < 3: Shows warning banner
      └─► If count >= 3: Triggers auto-submit
```

### 2. Teacher Quiz Creation Workflow

```
START
  │
  ├─► Teacher logs in
  │   └─► Authenticated session created (role = teacher)
  │
  ├─► Teacher views dashboard
  │   └─► Displays all created quizzes with stats
  │
  ├─► Teacher clicks "Create New Quiz"
  │   └─► Loads quiz_builder.html page
  │
  ├─► Quiz Builder Form
  │   │
  │   ├─► Fills in quiz metadata:
  │   │   ├─► Quiz Title (required)
  │   │   ├─► Description (optional)
  │   │   ├─► Duration in minutes (required)
  │   │   ├─► Passing score percentage (required)
  │   │   ├─► Shuffle questions toggle
  │   │   └─► Allow review toggle
  │   │
  │   ├─► Saves quiz (AJAX POST to /quiz/create/)
  │   │   │
  │   │   ├─► Backend validates input
  │   │   ├─► Creates Quiz record
  │   │   │   ├─► quiz_id auto-generated
  │   │   │   ├─► created_by = current_user
  │   │   │   ├─► status = "draft" (not published)
  │   │   │   └─► created_at = now
  │   │   │
  │   │   └─► Returns quiz_id and success message
  │   │
  │   └─► Quiz Builder Updates
  │       └─► Question add modal becomes active
  │
  ├─► Add Questions (Dynamic Process)
  │   │
  │   ├─► Teacher clicks "Add Question"
  │   │   └─► Modal popup appears
  │   │
  │   ├─► Fill Question Details:
  │   │   ├─► Question text (required)
  │   │   ├─► Question type dropdown (MCQ, T/F, Short Answer)
  │   │   ├─► Marks/Points (required)
  │   │   │
  │   │   └─► Based on question type:
  │   │       │
  │   │       ├─► MCQ:
  │   │       │   ├─► Add Option 1
  │   │       │   ├─► Add Option 2
  │   │       │   ├─► Add Option 3 (Optional)
  │   │       │   ├─► Add Option 4 (Optional)
  │   │       │   ├─► Select correct answer radio button
  │   │       │   └─► All options required
  │   │       │
  │   │       ├─► True/False:
  │   │       │   ├─► Select correct answer (True / False)
  │   │       │   └─► Options auto-generated
  │   │       │
  │   │       └─► Short Answer:
  │   │           ├─► Sample correct answer
  │   │           └─► Marking criteria
  │   │
  │   ├─► Submit Question (AJAX POST to /quiz/add_question/)
  │   │   │
  │   │   ├─► Backend validation:
  │   │   │   ├─► Check quiz exists and belongs to teacher
  │   │   │   ├─► Validate question text not empty
  │   │   │   ├─► Validate correct answer selected
  │   │   │   └─► Validate marks value > 0
  │   │   │
  │   │   ├─► Creates Question record
  │   │   │   ├─► question_id auto-generated
  │   │   │   ├─► quiz_fk = current quiz
  │   │   │   ├─── question_text
  │   │   │   ├─── question_type
  │   │   │   ├─── marks
  │   │   │   └─── order (auto-incremented)
  │   │   │
  │   │   ├─► For each option, creates QuestionOption record
  │   │   │   ├─── option_text
  │   │   │   ├─── question_fk
  │   │   │   └─── is_correct (boolean)
  │   │   │
  │   │   └─► Returns { success: true, question_count: X }
  │   │
  │   ├─► Modal closes, Question added to list
  │   │   └─► Updates question counter
  │   │
  │   └─► Repeat for next question (can add unlimited questions)
  │
  ├─► Question Management
  │   │
  │   ├─► Edit Question
  │   │   ├─► Click edit icon next to question
  │   │   ├─► Modal opens with pre-filled data
  │   │   ├─► Modify details
  │   │   └─► AJAX POST to update
  │   │
  │   ├─► Delete Question
  │   │   ├─► Click delete icon
  │   │   ├─► Confirmation dialog appears
  │   │   └─► AJAX DELETE removes from database
  │   │
  │   └─► Reorder Questions (if drag-drop enabled)
  │       └─► Updates question order field
  │
  ├─► Preview Quiz (Optional)
  │   │
  │   ├─► Teacher clicks "Preview"
  │   │   └─► Shows how quiz will appear to students
  │   │
  │   ├─► Displays all questions in order
  │   ├─► Shows options and correct answers
  │   │
  │   └─► Can close preview and continue editing
  │
  ├─► Publish Quiz
  │   │
  │   ├─► Teacher clicks "Publish Quiz"
  │   │   └─► Confirmation modal appears
  │   │
  │   ├─► Final Validation:
  │   │   ├─► At least 1 question required
  │   │   ├─► All fields filled
  │   │   ├─── Duration > 0
  │   │   └─── Passing score <= 100
  │   │
  │   ├─► AJAX POST to /quiz/publish/
  │   │   │
  │   │   ├─► Backend:
  │   │   │   ├─── Validates quiz ownership
  │   │   │   ├─── Sets quiz.status = "published"
  │   │   │   ├─── Sets published_at = now
  │   │   │   └─── Makes quiz available to students
  │   │   │
  │   │   └─► Returns success message
  │   │
  │   └─► Quiz now visible to students
  │
  ├─► View Quiz Analytics
  │   │
  │   ├─► Teacher clicks quiz name
  │   │   └─► Loads quiz_results.html
  │   │
  │   ├─► Dashboard shows:
  │   │   ├─► Total attempts count
  │   │   ├─► Pass rate percentage
  │   │   ├─► Average score
  │   │   ├─► Question difficulty analysis
  │   │   └─► Student performance table
  │   │
  │   └─► Detailed view: Click on attempt
  │       └─► Shows student's answers and scores
  │
  └─► END
```

### 3. Admin User Management Workflow

```
START
  │
  ├─► Admin logs in to /admin/
  │   └─► Django admin interface loads
  │
  ├─► Admin Dashboard
  │   │
  │   ├─► System Statistics:
  │   │   ├─► Total users count
  │   │   ├─► Active students count
  │   │   ├─► Active teachers count
  │   │   ├─► Total quizzes created
  │   │   └─► Total attempts taken
  │   │
  │   └─► Navigation menu
  │       ├─► Users
  │       ├─► Quizzes
  │       ├─► Attempts
  │       └─► Violations
  │
  ├─► User Management
  │   │
  │   ├─► View all users in table
  │   │   ├─► Username, Email, Role
  │   │   ├─► Status (Active/Inactive)
  │   │   └─► Join date
  │   │
  │   ├─► Create New User
  │   │   ├─► Click "Add User"
  │   │   ├─► Fill form:
  │   │   │   ├─► Username (unique, required)
  │   │   │   ├─► Email (required)
  │   │   │   ├─► Password (generated or custom)
  │   │   │   ├─► Role (Student/Teacher/Admin)
  │   │   │   ├─── First Name (optional)
  │   │   │   └─── Last Name (optional)
  │   │   │
  │   │   ├─► Backend validation
  │   │   ├─► Creates User record
  │   │   └─► Creates UserProfile with role
  │   │
  │   ├─► Edit User
  │   │   ├─► Click on username
  │   │   ├─── Can change:
  │   │   │   ├─── Email
  │   │   │   ├─── Role
  │   │   │   ├─── Status
  │   │   │   └─── Password
  │   │   │
  │   │   └─── Save changes
  │   │
  │   ├─► Deactivate User
  │   │   ├─► Set status = inactive
  │   │   ├─► User cannot login
  │   │   └─── Keep data intact
  │   │
  │   └─► Delete User (if needed)
  │       ├─► Confirmation dialog
  │       └─── Removes all records
  │
  ├─► Monitor Violations
  │   │
  │   ├─► View violations log
  │   │   ├─► Student name
  │   │   ├─► Quiz name
  │   │   ├─► Violation type
  │   │   ├─► Violation count
  │   │   └─► Timestamp
  │   │
  │   ├─► Filter/Search
  │   │   ├─► By student
  │   │   ├─► By quiz
  │   │   ├─► By violation type
  │   │   └─► By date range
  │   │
  │   └─► View attempt details
  │       ├─► Full attempt info
  │       ├─── All violations for that attempt
  │       └─── Final submission details
  │
  ├─► Manage Quizzes
  │   │
  │   ├─► View all quizzes
  │   │   ├─► Quiz name, teacher, date created
  │   │   ├─► Question count
  │   │   └─► Status (Draft/Published)
  │   │
  │   ├─► View quiz details
  │   │   ├─► All questions
  │   │   ├─── Options for each question
  │   │   └─── Difficulty analysis
  │   │
  │   ├─► Manage attempts for quiz
  │   │   ├─► All student attempts
  │   │   ├─── Scores, time spent
  │   │   └─── Violation count
  │   │
  │   └─► Archive/Delete quizzes
  │       ├─► Confirm action
  │       └─── Removes from active list
  │
  └─► END
```

### 4. Data Flow - Quiz Submission

```
┌─────────────────────────────────────────────────────────────────┐
│                         Client Side                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  Student clicks "Submit Quiz" button                             │
│         │                                                         │
│         ├─► Confirmation modal appears                           │
│         │   └─► "Are you sure you want to submit?"              │
│         │                                                         │
│         ├─► Student confirms                                     │
│         │   │                                                     │
│         │   └─► JavaScript triggers AJAX POST                   │
│         │       │                                                 │
│         │       └─► URL: /attempt/submit_quiz/                  │
│         │           Method: POST                                 │
│         │           Data: {attempt_id, quiz_id}                 │
│         │                                                         │
│         └─► Disable submit button (prevent double-click)        │
│             └─► Show loading spinner                             │
│                                                                   │
└────────────────────────────┬────────────────────────────────────┘
                             │
                    Network Request
                             │
┌────────────────────────────▼────────────────────────────────────┐
│                      Server Side - Views                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  attempt/views.py: submit_quiz_api() is called                  │
│         │                                                         │
│         ├─► 1. Validate Request                                 │
│         │   ├─► Check if user is authenticated                  │
│         │   ├─► Check if attempt belongs to user                │
│         │   └─► Check if attempt status is "in_progress"        │
│         │                                                         │
│         ├─► 2. Retrieve Data                                    │
│         │   ├─► Query: Attempt.objects.get(id=attempt_id)      │
│         │   ├─► Query: Answer.objects.filter(attempt=attempt)  │
│         │   └─► Query: Question.objects.filter(quiz=quiz)      │
│         │                                                         │
│         ├─► 3. Calculate Score                                  │
│         │   │                                                     │
│         │   ├─► correct_count = 0                               │
│         │   │   Loop through each Question in Quiz:             │
│         │   │   │                                                 │
│         │   │   └─► For each question:                          │
│         │   │       ├─► Get student's answer: Answer.objects... │
│         │   │       ├─► Get correct option:                     │
│         │   │       │   QuestionOption.objects.filter(          │
│         │   │       │       question=q, is_correct=True)        │
│         │   │       │                                             │
│         │   │       ├─► Compare:                                │
│         │   │       │   if student_answer == correct_answer:    │
│         │   │       │       correct_count += 1                  │
│         │   │       │       earned_marks += marks_for_q         │
│         │   │       │                                             │
│         │   │       └─► If wrong: earned_marks += 0             │
│         │   │                                                     │
│         │   └─► Total Score = (correct_count / total_q) * 100  │
│         │                                                         │
│         ├─► 4. Determine Pass/Fail                              │
│         │   │                                                     │
│         │   └─► Retrieve passing_score from quiz                │
│         │       if total_score >= passing_score:                │
│         │           status = "passed"                            │
│         │       else:                                             │
│         │           status = "failed"                            │
│         │                                                         │
│         ├─► 5. Calculate Time Spent                             │
│         │   │                                                     │
│         │   ├─► Get attempt.start_time                          │
│         │   ├─► end_time = current_time                         │
│         │   └─► time_spent = end_time - start_time              │
│         │       (convert to minutes)                             │
│         │                                                         │
│         ├─► 6. Update Attempt Record                            │
│         │   │                                                     │
│         │   ├─► attempt.status = "submitted"                    │
│         │   ├─► attempt.end_time = current_time                 │
│         │   ├─► attempt.score = total_score                     │
│         │   ├─► attempt.pass_fail = status                      │
│         │   ├─► attempt.time_spent = time_spent (minutes)       │
│         │   └─► attempt.save()  [UPDATE query]                  │
│         │                                                         │
│         ├─► 7. Prepare Response Data                            │
│         │   │                                                     │
│         │   └─► response_data = {                               │
│         │       'success': True,                                │
│         │       'score': total_score,                           │
│         │       'passing_score': quiz.passing_score,            │
│         │       'status': status,  ('passed'/'failed')          │
│         │       'time_spent': time_spent,                       │
│         │       'total_questions': total_q,                     │
│         │       'correct_answers': correct_count,               │
│         │       'redirect_url': '/attempt/results/{attempt_id}' │
│         │     }                                                   │
│         │                                                         │
│         └─► Return JSON response (200 OK)                       │
│                                                                   │
└────────────────────────────┬────────────────────────────────────┘
                             │
                    JSON Response
                             │
┌────────────────────────────▼────────────────────────────────────┐
│                         Client Side                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  JavaScript receives response                                    │
│         │                                                         │
│         ├─► Check if success == true                            │
│         │                                                         │
│         ├─► Hide loading spinner                                │
│         │   └─► Enable submit button                            │
│         │                                                         │
│         ├─► Extract response data:                              │
│         │   ├─► score                                           │
│         │   ├─► status (passed/failed)                          │
│         │   ├─► redirect_url                                    │
│         │   └─► time_spent                                      │
│         │                                                         │
│         ├─► Show success message                                │
│         │   └─► Toast/Modal: "Quiz submitted successfully!"     │
│         │                                                         │
│         └─► Redirect to results page                            │
│             └─► window.location.href = redirect_url             │
│                 (navigate to /attempt/results/{attempt_id})      │
│                                                                   │
└────────────────────────────┬────────────────────────────────────┘
                             │
                  Browser Navigation
                             │
┌────────────────────────────▼────────────────────────────────────┐
│              Results Page (HTML Template)                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  attempt/views.py: results_view() is called                     │
│         │                                                         │
│         ├─► Retrieve attempt from database                      │
│         ├─► Retrieve all answers for this attempt               │
│         ├─► Render template with context:                       │
│         │   ├─── attempt_object                                 │
│         │   ├─── score, status, time_spent                      │
│         │   ├─── answers (with correct/incorrect status)        │
│         │   ├─── quiz_object                                    │
│         │   └─── violation_summary                              │
│         │                                                         │
│         └─► Return rendered HTML page                           │
│                                                                   │
│  Display to Student:                                             │
│         │                                                         │
│         ├─► Large score display (X/100)                         │
│         ├─► Pass/Fail badge with color                          │
│         ├─► Time spent information                              │
│         ├─► Violations summary (if any)                         │
│         │                                                         │
│         ├─► Question Review Section (if allowed):               │
│         │   └─► For each question:                              │
│         │       ├─► Question text                               │
│         │       ├─► Your answer                                 │
│         │       ├─► Correct answer                              │
│         │       ├─► Marks earned                                │
│         │       └─► Status indicator (✓ or ✗)                   │
│         │                                                         │
│         └─► Back to Dashboard button                            │
│             └─► Navigate to /student/dashboard/                 │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## Module Documentation

### Users App (`users/`)

**Purpose**: Handle user authentication, registration, and profile management.

**Models**:
- `User` (Custom extension of Django's User)
  - Fields: username, email, password_hash, first_name, last_name, is_active, date_joined
  - Relationships: One-to-one with UserProfile

- `UserProfile`
  - Fields: user (FK), role (student/teacher/admin), department, roll_no, created_at
  - Methods: `get_user_role()`, `is_student()`, `is_teacher()`, `is_admin()`

**Views**:
- `login_view()` - POST form, validate credentials, create session
- `register_view()` - GET form display, POST create user + profile
- `logout_view()` - Clear session, redirect to login
- `profile_view()` - Display user profile

**URLs**:
```
/user/login/            → login_view
/user/register/         → register_view
/user/logout/           → logout_view
/user/profile/          → profile_view
```

### Quiz App (`quiz/`)

**Purpose**: Create, manage, and publish quizzes with questions and options.

**Models**:
- `Quiz`
  - Fields: title, description, created_by (FK User), duration (minutes), passing_score, shuffle_questions, allow_review, status (draft/published), created_at, published_at
  - Methods: `get_total_marks()`, `is_published()`, `get_questions_count()`

- `Question`
  - Fields: quiz (FK), question_text, question_type (MCQ/TF/SHORT), marks, order, created_at
  - Methods: `get_options()`, `get_correct_option()`, `get_question_type_display()`

- `QuestionOption`
  - Fields: question (FK), option_text, is_correct, order
  - Constraints: Only one option per question should have is_correct=True

**Views**:
- `quiz_list_view()` - Display all published quizzes for student
- `create_quiz_view()` - POST to create new quiz (teachers only)
- `edit_quiz_view()` - GET/POST to edit quiz
- `add_question_view()` - AJAX POST to add question to quiz
- `delete_question_view()` - AJAX DELETE to remove question
- `publish_quiz_view()` - POST to change status to published
- `teacher_quiz_dashboard()` - View teacher's quizzes with analytics

**URLs**:
```
/quiz/list/                    → quiz_list_view
/quiz/create/                  → create_quiz_view
/quiz/edit/<id>/               → edit_quiz_view
/quiz/add_question/            → add_question_view (AJAX)
/quiz/delete_question/<id>/    → delete_question_view (AJAX)
/quiz/publish/<id>/            → publish_quiz_view
/quiz/<id>/results/            → quiz_results_analytics
```

### Attempts App (`attempts/`)

**Purpose**: Manage quiz attempts, answer tracking, and score calculation.

**Models**:
- `Attempt`
  - Fields: user (FK), quiz (FK), start_time, end_time, status (in_progress/submitted/auto_submitted), score, time_spent (minutes), created_at
  - Methods: `calculate_score()`, `is_active()`, `time_remaining()`, `get_duration_in_seconds()`

- `Answer`
  - Fields: attempt (FK), question (FK), answer_text, created_at, updated_at
  - Methods: `is_correct()`, `get_marks_earned()`

**Views**:
- `start_quiz_view()` - GET quiz_attempt.html, POST create Attempt
- `quiz_attempt_view()` - Display quiz interface with timer
- `save_answer_view()` - AJAX POST save individual answer
- `submit_quiz_view()` - AJAX POST calculate score and submit
- `results_view()` - Display results page
- `attempt_history_view()` - Show all student attempts

**URLs**:
```
/attempt/start/<quiz_id>/      → start_quiz_view
/attempt/<id>/                 → quiz_attempt_view
/attempt/save_answer/          → save_answer_view (AJAX)
/attempt/submit_quiz/          → submit_quiz_view (AJAX)
/attempt/results/<id>/         → results_view
/attempt/history/              → attempt_history_view
```

### Proctoring App (`proctoring/`)

**Purpose**: Monitor and log academic integrity violations during quizzes.

**Models**:
- `Violation`
  - Fields: attempt (FK), violation_type (tab_switch/window_blur/dev_tools/right_click), detected_at, ip_address, user_agent
  - Methods: `get_violation_description()`, `__str__()`

**Views**:
- `log_violation_view()` - AJAX POST receive violation event
- `get_violation_count_view()` - AJAX GET current violation count
- `violations_list_view()` - Admin view of all violations

**JavaScript** (`static/js/proctoring.js`):
- `initProctoring()` - Initialize all monitors
- `detectTabSwitch()` - Monitor document.hidden property
- `detectWindowBlur()` - Monitor window blur/focus events
- `blockDevTools()` - Block F12 and other dev tool keys
- `preventRightClick()` - Disable context menu
- `sendViolation()` - AJAX POST violation to server

**URLs**:
```
/proctoring/log_violation/     → log_violation_view (AJAX)
/proctoring/violation_count/   → get_violation_count_view (AJAX)
/proctoring/violations/        → violations_list_view (Admin)
```

---

## API Reference

### Quiz Management APIs

#### Get All Quizzes
```
GET /quiz/list/
Response: {
  "quizzes": [
    {
      "id": 1,
      "title": "Python Basics",
      "duration": 30,
      "questions_count": 10,
      "status": "published"
    }
  ]
}
```

#### Create Quiz
```
POST /quiz/create/
Body: {
  "title": "Advanced Python",
  "description": "Advanced concepts",
  "duration": 45,
  "passing_score": 60,
  "shuffle_questions": true,
  "allow_review": true
}
Response: {
  "success": true,
  "quiz_id": 5,
  "message": "Quiz created successfully"
}
```

#### Add Question to Quiz
```
POST /quiz/add_question/
Body: {
  "quiz_id": 5,
  "question_text": "What is Python?",
  "question_type": "MCQ",
  "marks": 5,
  "options": [
    {"text": "Programming Language", "is_correct": true},
    {"text": "Snake", "is_correct": false}
  ]
}
Response: {
  "success": true,
  "question_id": 42,
  "question_count": 11
}
```

#### Publish Quiz
```
POST /quiz/publish/<quiz_id>/
Body: {}
Response: {
  "success": true,
  "message": "Quiz published successfully",
  "published_at": "2026-05-11T10:30:00Z"
}
```

### Attempt APIs

#### Start Quiz
```
POST /attempt/start/<quiz_id>/
Body: {}
Response: {
  "success": true,
  "attempt_id": 123,
  "redirect_url": "/attempt/123/"
}
```

#### Save Answer
```
POST /attempt/save_answer/
Body: {
  "attempt_id": 123,
  "question_id": 42,
  "answer_text": "Option 1"
}
Response: {
  "success": true,
  "message": "Answer saved"
}
```

#### Submit Quiz
```
POST /attempt/submit_quiz/
Body: {
  "attempt_id": 123,
  "quiz_id": 5
}
Response: {
  "success": true,
  "score": 85,
  "status": "passed",
  "time_spent": 28,
  "correct_answers": 8,
  "total_questions": 10,
  "redirect_url": "/attempt/results/123/"
}
```

#### Get Results
```
GET /attempt/results/<attempt_id>/
Response: HTML page with:
- Score display
- Pass/fail status
- Question review
- Violation summary
```

### Proctoring APIs

#### Log Violation
```
POST /proctoring/log_violation/
Body: {
  "attempt_id": 123,
  "violation_type": "tab_switch"
}
Response: {
  "success": true,
  "violation_count": 1,
  "auto_submit": false
}
```

#### Get Violation Count
```
GET /proctoring/violation_count/<attempt_id>/
Response: {
  "violation_count": 1,
  "violations": [
    {
      "type": "tab_switch",
      "detected_at": "2026-05-11T10:35:00Z"
    }
  ]
}
```

---

## Database Schema

### Core Tables

```sql
-- Users Table
users_user
├── id (PK)
├── username (UNIQUE)
├── email (UNIQUE)
├── password (hashed)
├── first_name
├── last_name
├── is_active (BOOL)
├── date_joined (DATETIME)
└── updated_at (DATETIME)

-- User Profile Table
users_userprofile
├── id (PK)
├── user_id (FK → users_user.id, UNIQUE)
├── role (student/teacher/admin)
├── department (VARCHAR)
├── roll_no (VARCHAR)
├── created_at (DATETIME)
└── updated_at (DATETIME)

-- Quiz Table
quiz_quiz
├── id (PK)
├── title (VARCHAR)
├── description (TEXT)
├── created_by_id (FK → users_user.id)
├── duration (INT, minutes)
├── passing_score (INT, percentage)
├── shuffle_questions (BOOL)
├── allow_review (BOOL)
├── status (draft/published)
├── created_at (DATETIME)
├── published_at (DATETIME, nullable)
└── updated_at (DATETIME)

-- Question Table
quiz_question
├── id (PK)
├── quiz_id (FK → quiz_quiz.id)
├── question_text (TEXT)
├── question_type (MCQ/TF/SHORT)
├── marks (INT)
├── order (INT)
├── created_at (DATETIME)
└── updated_at (DATETIME)

-- Question Option Table
quiz_questionoption
├── id (PK)
├── question_id (FK → quiz_question.id)
├── option_text (VARCHAR)
├── is_correct (BOOL)
├── order (INT)
├── created_at (DATETIME)
└── updated_at (DATETIME)

-- Attempt Table
attempts_attempt
├── id (PK)
├── user_id (FK → users_user.id)
├── quiz_id (FK → quiz_quiz.id)
├── start_time (DATETIME)
├── end_time (DATETIME, nullable)
├── status (in_progress/submitted/auto_submitted)
├── score (DECIMAL)
├── time_spent (INT, minutes, nullable)
├── created_at (DATETIME)
└── updated_at (DATETIME)

-- Answer Table
attempts_answer
├── id (PK)
├── attempt_id (FK → attempts_attempt.id)
├── question_id (FK → quiz_question.id)
├── answer_text (TEXT)
├── created_at (DATETIME)
└── updated_at (DATETIME)

-- Violation Table
proctoring_violation
├── id (PK)
├── attempt_id (FK → attempts_attempt.id)
├── violation_type (tab_switch/window_blur/dev_tools/right_click)
├── detected_at (DATETIME)
├── ip_address (VARCHAR)
├── user_agent (TEXT)
├── created_at (DATETIME)
└── updated_at (DATETIME)

-- Indexes (for performance)
CREATE INDEX idx_quiz_created_by ON quiz_quiz(created_by_id);
CREATE INDEX idx_attempt_user_quiz ON attempts_attempt(user_id, quiz_id);
CREATE INDEX idx_answer_attempt ON attempts_answer(attempt_id);
CREATE INDEX idx_violation_attempt ON proctoring_violation(attempt_id);
```

### Entity Relationship Diagram

```
                    ┌────────────────┐
                    │   users_user   │
                    ├────────────────┤
                    │ id (PK)        │
                    │ username       │
                    │ email          │
                    │ password       │
                    │ is_active      │
                    │ date_joined    │
                    └────────────────┘
                      ▲    ▲    ▲
                      │    │    │
         ┌────────────┘    │    └──────────────┐
         │                 │                    │
    ┌────▼─────────────┐   │    ┌──────────────▼──┐
    │ userprofile      │   │    │ quiz_quiz       │
    │ (role, dept)     │   │    │ (title, desc)   │
    └──────────────────┘   │    └──────────────────┘
                           │        ▲
                      ┌────▼──┐    │
                      │ 1:M    │    │
                      │        │    │ 1:M (created_by)
               ┌──────▼──────────────▼──────┐
               │    attempts_attempt         │
               ├──────────────────────────────┤
               │ id (PK)                      │
               │ user_id (FK)                │
               │ quiz_id (FK)                │
               │ start_time, end_time        │
               │ status, score               │
               └──────────────────────────────┘
                      ▲         ▲
                      │ 1:M     │ 1:M
         ┌────────────┼─────────┼─────────────┐
         │            │         │             │
    ┌────▼──────┐ ┌──▼────────▼──┐ ┌────────▼──┐
    │  answers  │ │  violation   │ │ question  │
    │           │ │  (type, IP)  │ │           │
    └───────────┘ └──────────────┘ │ (text,    │
                                    │  marks)   │
                                    └──────────┬┘
                                              │
                                         1:M  │
                                    ┌─────────▼──────────┐
                                    │ questionoption     │
                                    │ (text, is_correct) │
                                    └────────────────────┘
```

---

## Installation & Deployment

### Local Development Setup

#### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

#### Installation Steps

1. **Clone Repository**
   ```bash
   cd s:\NIKKA_Don\
   # Repository already available in AI_QUIZ_PLATFORM folder
   ```

2. **Create Virtual Environment** (if not already created)
   ```bash
   python -m venv venv
   ```

3. **Activate Virtual Environment**
   - Windows (PowerShell):
     ```bash
     Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
     .\venv\Scripts\Activate.ps1
     ```
   - Windows (CMD):
     ```bash
     venv\Scripts\activate.bat
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Apply Database Migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create Superuser** (if needed)
   ```bash
   python manage.py createsuperuser
   # Follow prompts to create admin user
   ```

7. **Collect Static Files** (for production)
   ```bash
   python manage.py collectstatic --noinput
   ```

8. **Run Development Server**
   ```bash
   python manage.py runserver
   ```
   Access at: http://127.0.0.1:8000/

### Production Deployment

#### Using Gunicorn & Nginx

1. **Install Production Dependencies**
   ```bash
   pip install gunicorn django-cors-headers python-decouple
   ```

2. **Update Settings for Production**
   - Set `DEBUG = False`
   - Add your domain to `ALLOWED_HOSTS`
   - Set `SECRET_KEY` from environment variable
   - Use PostgreSQL instead of SQLite

3. **Create Systemd Service File**
   ```
   # /etc/systemd/system/quiztech.service
   [Unit]
   Description=QuizTech Django Application
   After=network.target
   
   [Service]
   Type=notify
   User=www-data
   WorkingDirectory=/var/www/quiztech
   ExecStart=/var/www/quiztech/venv/bin/gunicorn \
       --workers 4 \
       --bind 127.0.0.1:8000 \
       quiz_platform.wsgi:application
   Restart=always
   
   [Install]
   WantedBy=multi-user.target
   ```

4. **Nginx Configuration**
   ```nginx
   # /etc/nginx/sites-available/quiztech
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
       
       location /static/ {
           alias /var/www/quiztech/static/;
       }
   }
   ```

5. **Start Services**
   ```bash
   sudo systemctl start quiztech
   sudo systemctl enable quiztech
   sudo systemctl restart nginx
   ```

---

## Feature Guide

### For Students

#### Dashboard
- **Overview**: View all available quizzes, your attempt history, and statistics
- **Statistics Cards**: 
  - Attempts: Total quizzes you've attempted
  - Average Score: Mean of all your quiz scores
  - Available Quizzes: Number of published quizzes
- **Pending Quizzes**: Quizzes you haven't started yet
- **In Progress**: Quizzes you started but haven't submitted
- **Completed**: Past quizzes with your scores

#### Taking a Quiz
1. Click "Start Quiz" on available quiz
2. Quiz timer starts (countdown from duration)
3. Select answers for each question
4. Use question navigator to jump between questions
5. Answers auto-save every 10 seconds
6. Click "Submit" when done (or time expires)
7. Review your results immediately

#### Proctoring Monitoring
- **Tab Switch Warning**: "You switched tabs! (Violation 1/3)"
- **Window Blur Warning**: "Keep window focused! (Violation 2/3)"
- **Developer Tools Blocked**: Cannot press F12 or open DevTools
- **Auto-Submit**: After 3 violations, quiz auto-submits

#### Results Review
- View final score and pass/fail status
- Review all questions (if allowed)
- See your answers vs. correct answers
- View marks earned per question
- Check violation summary

### For Teachers

#### Creating a Quiz
1. Go to "Create New Quiz"
2. Fill quiz details:
   - Title (e.g., "Python Fundamentals")
   - Description (optional)
   - Duration (in minutes)
   - Passing score (percentage to pass)
   - Options: Shuffle questions, Allow review
3. Click "Create Quiz" (saves as draft)
4. Add questions using "Add Question" modal:
   - Write question text
   - Select type (MCQ, True/False, Short Answer)
   - Add options (for MCQ)
   - Mark correct answer
   - Set marks/points
5. Repeat for all questions
6. Preview quiz (optional)
7. Click "Publish Quiz" when ready

#### Managing Quizzes
- **Edit**: Click quiz to modify (only in draft mode)
- **Delete**: Remove quiz (only in draft mode)
- **Publish**: Make quiz available to students
- **Results**: Click to see all student attempts and analytics

#### Analytics
- **Total Attempts**: How many students took the quiz
- **Pass Rate**: Percentage of students who passed
- **Average Score**: Mean score across all attempts
- **Difficulty**: Which questions students struggled with
- **Student List**: Click to see individual student's attempt

### For Admins

#### User Management
1. Go to Django admin: http://localhost:8000/admin/
2. Click "Users" section
3. View all users in table format
4. **Add User**: Click "Add User" button
   - Username (required, unique)
   - Email (required)
   - Password (auto-generated or custom)
   - First/Last names (optional)
   - Select role (Student/Teacher/Admin)
   - Set active status
5. **Edit User**: Click username to modify
6. **Deactivate**: Uncheck "active" checkbox
7. **Delete**: Use delete button (with confirmation)

#### System Monitoring
- **Dashboard Stats**: Total users, quizzes, attempts
- **Violations Log**: All proctoring violations
- **User Roles**: Filter by Student/Teacher/Admin
- **Activity Timeline**: Recent quiz attempts and violations

#### Backup & Maintenance
- Regular database backups (before major changes)
- Monitor disk space for sqlite3/media files
- Review violation patterns (excessive cheating attempts)
- Archive old quizzes (if storage is concern)

---

## Troubleshooting

### Common Issues & Solutions

#### 1. **Quiz Timer Not Working**
**Problem**: Countdown timer doesn't update
**Solution**:
- Check browser console (F12 → Console tab)
- Verify JavaScript is enabled
- Clear browser cache
- Check if `proctoring.js` is loaded
- Restart browser

#### 2. **Auto-Save Not Working**
**Problem**: Answers not saving automatically
**Solution**:
- Check network connection
- Verify CSRF token in HTML (`{% csrf_token %}`)
- Check `/attempt/save_answer/` endpoint responds (F12 → Network)
- Ensure `attempt_status = "in_progress"`
- Clear browser cache

#### 3. **Proctoring Violations Not Triggering**
**Problem**: Tab switches not detected
**Solution**:
- Verify `proctoring.js` is loaded
- Check browser console for errors
- Ensure JavaScript is enabled
- Test with actual tab switch (not incognito mode)
- Check `/proctoring/log_violation/` endpoint

#### 4. **Database Migration Errors**
**Problem**: `python manage.py migrate` fails
**Solution**:
```bash
# Check migration status
python manage.py showmigrations

# If stuck, make new migrations
python manage.py makemigrations

# Force migrate (if safe)
python manage.py migrate --fake-initial

# For development, reset database
python manage.py migrate users zero
python manage.py migrate
```

#### 5. **Static Files Not Loading (CSS/JS)**
**Problem**: Website looks unstyled
**Solution**:
```bash
# Collect static files
python manage.py collectstatic --noinput

# For development, ensure DEBUG=True
# Check STATIC_URL and STATIC_ROOT in settings.py
```

#### 6. **Cannot Login**
**Problem**: Authentication fails
**Solution**:
- Verify user exists: `python manage.py shell`
  ```python
  from django.contrib.auth import get_user_model
  User = get_user_model()
  User.objects.filter(username='username').exists()
  ```
- Reset password for test user
- Verify user is active: `user.is_active = True`
- Check email for issues

#### 7. **Score Calculation Wrong**
**Problem**: Quiz scores don't match expected results
**Solution**:
- Verify correct answer marked in question
- Check if multiple options marked as correct
- Ensure marks are properly set for questions
- Manually calculate: (correct_count / total_questions) * 100
- Check Answer records in database

#### 8. **High Memory Usage**
**Problem**: Server slow or crashes
**Solution**:
- Optimize quiz queries (use `select_related`, `prefetch_related`)
- Enable pagination for long lists
- Archive old attempts
- Use database indexes
- Monitor with: `python manage.py shell`
  ```python
  from django.db import connection
  from django.test.utils import CaptureQueriesContext
  ```

---

## Development Best Practices

### Code Organization
- Keep views focused on request/response
- Move business logic to models
- Use utilities for repeated logic
- Create custom managers for complex queries

### Security
- Always use `@login_required` decorator
- Check user permissions in views
- Validate all user inputs
- Use `@csrf_protect` for forms
- Sanitize user-generated content

### Performance
- Use `select_related` for FK relationships
- Use `prefetch_related` for reverse relations
- Add database indexes for frequently queried fields
- Cache expensive calculations
- Paginate large result sets

### Testing
- Write unit tests for models
- Test views with `TestCase`
- Test forms with mock data
- Create test fixtures for consistent data

### Documentation
- Update docstrings when changing logic
- Comment complex algorithms
- Keep README up to date
- Document API endpoints

---

## Support & Resources

- **Django Documentation**: https://docs.djangoproject.com/
- **Tailwind CSS**: https://tailwindcss.com/docs
- **SQLite Reference**: https://www.sqlite.org/docs.html
- **Python Documentation**: https://docs.python.org/3/

**Project Repository**: s:\NIKKA_Don\AI_QUIZ_PLATFORM

---

**Last Updated**: May 11, 2026
**Version**: 1.0.0
**Status**: Production Ready ✅
