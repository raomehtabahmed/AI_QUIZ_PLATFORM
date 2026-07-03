# SRS Document Generation Prompt for QuizTech Platform

## Project Context

Generate a comprehensive Software Requirements Specification (SRS) document for **QuizTech** - an AI-based online quiz platform built with Django. The document should be professional, detailed, and suitable for stakeholders, developers, and project managers.

---

## PROJECT OVERVIEW

### Project Name
**QuizTech - AI-Based Online Quiz Platform with Proctoring**

### Project Description
QuizTech is a modern, Django-based examination platform designed for educational institutions. It provides a secure, proctored environment for students to take quizzes while enabling teachers to create, manage, and analyze assessments. The platform features real-time monitoring through proctoring, a premium glassmorphism UI with dark mode, and comprehensive analytics.

### Project Objectives
1. Provide a secure online examination platform with real-time proctoring capabilities
2. Enable teachers to create and manage dynamic quizzes with multiple question types
3. Deliver a superior user experience with modern UI/UX design
4. Track student performance with detailed analytics
5. Prevent exam malpractice through automated violation detection and logging
6. Support role-based access control (Student, Teacher, Admin)

### Target Users
- **Students**: Take quizzes in a proctored environment, review results
- **Teachers**: Create quizzes, manage students, analyze performance
- **Administrators**: Manage users, monitor system health, view platform analytics

---

## TECHNOLOGY STACK

| Component | Technology | Version |
|-----------|-----------|---------|
| Backend Framework | Django | 5.1.4 |
| Backend Language | Python | 3.8+ |
| Database | SQLite (Dev) / PostgreSQL (Prod) | Latest |
| Frontend Framework | Django Templates | Built-in |
| CSS Framework | Tailwind CSS | Latest (CDN) |
| JavaScript | Vanilla ES6+ | Modern |
| Image Processing | Pillow | 12.2.0 |
| Server (Prod) | Gunicorn + Nginx | Latest |
| Authentication | Django Session Auth | Built-in |
| CSRF Protection | Django CSRF Token | Built-in |

---

## CORE FEATURES & REQUIREMENTS

### 1. USER MANAGEMENT & AUTHENTICATION

#### Functional Requirements

**1.1 User Registration**
- REQ-AUTH-001: System shall allow new users to register with email and password
- REQ-AUTH-002: System shall validate password strength (minimum 8 characters, mixed case recommended)
- REQ-AUTH-003: System shall require users to select a role during registration (Student/Teacher)
- REQ-AUTH-004: System shall prevent duplicate email registrations
- REQ-AUTH-005: System shall create a UserProfile with role, roll_no, and department fields
- REQ-AUTH-006: Roll number shall be optional, departmental field shall be required

**1.2 User Login**
- REQ-AUTH-007: System shall authenticate users via email/username and password
- REQ-AUTH-008: System shall establish session after successful authentication
- REQ-AUTH-009: System shall redirect to role-based dashboard after login
- REQ-AUTH-010: System shall display error message for invalid credentials
- REQ-AUTH-011: System shall log failed login attempts (for security auditing)

**1.3 User Logout**
- REQ-AUTH-012: System shall terminate user session on logout
- REQ-AUTH-013: System shall clear session cookies
- REQ-AUTH-014: System shall redirect to login page after logout

**1.4 User Profiles**
- REQ-AUTH-015: System shall maintain UserProfile with fields: role, roll_no, department
- REQ-AUTH-016: System shall allow users to view their profile information
- REQ-AUTH-017: System shall allow users to update their profile (except role)

---

### 2. STUDENT FEATURES

#### Functional Requirements

**2.1 Student Dashboard**
- REQ-STU-001: System shall display student dashboard with bento grid layout
- REQ-STU-002: Dashboard shall show statistics cards:
  - Total quiz attempts (lifetime)
  - Average score across all attempts
  - Number of available quizzes
  - Number of passed quizzes
- REQ-STU-003: Dashboard shall display "Pending Quizzes" section listing:
  - Quiz title
  - Quiz duration
  - Start button
- REQ-STU-004: Dashboard shall display "In-Progress Quizzes" section with:
  - Quiz title
  - Time remaining
  - Continue button (links to active attempt)
- REQ-STU-005: Dashboard shall display "Completed Quizzes" section with:
  - Quiz title
  - Score obtained
  - Pass/Fail status
  - View Results link

**2.2 Quiz Attempt Interface**
- REQ-STU-006: System shall start quiz attempt when student clicks "Start Quiz"
- REQ-STU-007: System shall create QuizAttempt record with status "in_progress"
- REQ-STU-008: System shall display current question with:
  - Question number (e.g., "Question 5 of 10")
  - Question text
  - Marks allocated
  - Question type indicator
- REQ-STU-009: System shall display options as radio buttons for MCQ/True-False
- REQ-STU-010: System shall allow short answer input for short answer questions
- REQ-STU-011: System shall display countdown timer showing remaining time
- REQ-STU-012: Timer shall update every 1 second
- REQ-STU-013: Timer color shall change:
  - Green: > 5 minutes remaining
  - Yellow: 2-5 minutes remaining
  - Red: < 2 minutes remaining
- REQ-STU-014: System shall display warning when < 1 minute remaining
- REQ-STU-015: System shall display question navigation grid showing:
  - All question numbers
  - Visited/Unvisited status
  - Answered/Unanswered status
- REQ-STU-016: Student shall navigate between questions via grid or Previous/Next buttons

**2.3 Answer Auto-Saving**
- REQ-STU-017: System shall auto-save answers every 10 seconds if changes exist
- REQ-STU-018: System shall save answer via AJAX POST to /attempt/save_answer/
- REQ-STU-019: Saved answers shall not interrupt quiz flow
- REQ-STU-020: System shall display "Saving..." indicator during auto-save
- REQ-STU-021: System shall manually save answer when student navigates between questions

**2.4 Quiz Submission**
- REQ-STU-022: Student shall have submit button visible on last question
- REQ-STU-023: System shall show confirmation modal before submission
- REQ-STU-024: System shall auto-submit quiz when time expires
- REQ-STU-025: System shall auto-submit after 3 proctoring violations (REQ-PROC-007)
- REQ-STU-026: System shall calculate final score upon submission
  - Score = (Correct Answers / Total Questions) × 100
- REQ-STU-027: System shall determine Pass/Fail based on passing_score threshold
- REQ-STU-028: System shall record submission timestamp and time spent

**2.5 Results & Review**
- REQ-STU-029: System shall display results page after submission
- REQ-STU-030: Results page shall show:
  - Score (numerical and percentage)
  - Pass/Fail status with visual indicator (green/red badge)
  - Time spent on quiz
  - Submission timestamp
- REQ-STU-031: System shall allow review of all questions if "allow_review" = true
- REQ-STU-032: Review section shall display:
  - Question text
  - Student's answer
  - Correct answer (if available)
  - Marks earned for that question
- REQ-STU-033: System shall display violation summary:
  - Total violations logged
  - Violation types and timestamps
- REQ-STU-034: Student shall have "Back to Dashboard" button

**2.6 Quiz History**
- REQ-STU-035: System shall maintain attempt history for each student
- REQ-STU-036: Student shall view all past attempts with scores and dates
- REQ-STU-037: Student shall click to re-view any completed attempt's results

---

### 3. TEACHER FEATURES

#### Functional Requirements

**3.1 Teacher Dashboard**
- REQ-TEA-001: System shall display teacher dashboard with statistics:
  - Total quizzes created (count)
  - Published quizzes (count)
  - Total student attempts (aggregate)
  - Average student performance (%)
- REQ-TEA-002: Dashboard shall show quizzes management table with columns:
  - Quiz title
  - Questions count
  - Duration
  - Passing score
  - Published status
  - Creation date
  - Actions (Edit, View Results, Delete)

**3.2 Quiz Creation**
- REQ-TEA-003: Teacher shall click "Create New Quiz" button
- REQ-TEA-004: System shall display quiz builder form with fields:
  - Quiz Title (required, string)
  - Description (optional, text)
  - Duration (required, minutes)
  - Passing Score (required, percentage 0-100)
  - Shuffle Questions (toggle, default=false)
  - Allow Review After Submission (toggle, default=true)
- REQ-TEA-005: System shall validate all required fields before saving
- REQ-TEA-006: System shall create Quiz record with status = "draft"
- REQ-TEA-007: System shall assign created_by = current_teacher
- REQ-TEA-008: System shall generate unique quiz_id

**3.3 Question Management**
- REQ-TEA-009: Teacher shall add questions via "Add Question" modal
- REQ-TEA-010: Modal shall have fields:
  - Question Text (required)
  - Question Type dropdown (MCQ / True-False / Short Answer)
  - Marks (required, > 0)
  - Image Upload (optional)
- REQ-TEA-011: For MCQ type:
  - Teacher shall add multiple options (minimum 2, suggested max 4)
  - Each option shall have text field
  - Teacher shall select one option as correct via radio button
  - All options required before saving
- REQ-TEA-012: For True-False type:
  - Options auto-generated (True / False)
  - Teacher shall select correct answer
- REQ-TEA-013: For Short Answer type:
  - Sample correct answer field (reference)
  - Marking criteria/instructions field
- REQ-TEA-014: System shall validate question has at least one option
- REQ-TEA-015: System shall validate correct answer is marked
- REQ-TEA-016: System shall save question via AJAX POST
- REQ-TEA-017: System shall display saved question in quiz
- REQ-TEA-018: System shall track question order/sequence

**3.4 Question Editing & Deletion**
- REQ-TEA-019: Teacher shall edit question via edit icon
- REQ-TEA-020: System shall pre-fill edit modal with question data
- REQ-TEA-021: System shall update question and all options
- REQ-TEA-022: Teacher shall delete question via delete icon
- REQ-TEA-023: System shall show confirmation before deletion
- REQ-TEA-024: System shall remove all answers referencing deleted question

**3.5 Quiz Publishing**
- REQ-TEA-025: Teacher shall publish quiz via "Publish" button
- REQ-TEA-026: System shall validate before publishing:
  - Quiz has at least 1 question
  - All required fields filled
  - Duration > 0
  - Passing score <= 100
- REQ-TEA-027: System shall show confirmation modal
- REQ-TEA-028: System shall set quiz status = "published"
- REQ-TEA-029: System shall set published_at timestamp
- REQ-TEA-030: Published quizzes shall be visible to students

**3.6 Quiz Analytics & Results**
- REQ-TEA-031: Teacher shall view quiz results via "View Results" button
- REQ-TEA-032: Results page shall display:
  - Total attempts count
  - Pass rate (%)
  - Average score (%)
  - Highest score
  - Lowest score
- REQ-TEA-033: Results page shall show question-wise analysis:
  - Question text
  - Correct answer percentage
  - Most selected option
  - Difficulty indicator
- REQ-TEA-034: Teacher shall view individual student attempt details
- REQ-TEA-035: Individual attempt view shall show:
  - Student name
  - Submission timestamp
  - Time spent
  - Final score
  - All questions with student's answers and correct answers

**3.7 Quiz Management**
- REQ-TEA-036: Teacher shall edit quiz settings (title, duration, etc.)
- REQ-TEA-037: Teacher shall delete quiz (with confirmation)
- REQ-TEA-038: Deleting quiz shall cascade-delete all attempts and answers
- REQ-TEA-039: Teacher shall unpublish quiz (soft delete)

---

### 4. ADMIN FEATURES

#### Functional Requirements

**4.1 Admin Dashboard**
- REQ-ADM-001: System shall display admin dashboard with system statistics:
  - Total users (count)
  - Active students (count)
  - Active teachers (count)
  - Total quizzes (count)
  - Total quiz attempts (count)
  - System health status
- REQ-ADM-002: Dashboard shall show user management table with columns:
  - Username
  - Email
  - Role
  - Department
  - Status (Active/Inactive)
  - Actions (View, Edit, Deactivate)

**4.2 User Management**
- REQ-ADM-003: Admin shall view all users with filters:
  - By role (Student/Teacher/Admin)
  - By department
  - By status
- REQ-ADM-004: Admin shall view user profile details
- REQ-ADM-005: Admin shall deactivate user account
- REQ-ADM-006: Admin shall reactivate deactivated accounts
- REQ-ADM-007: Admin shall reset user password

**4.3 System Monitoring**
- REQ-ADM-008: Admin shall view platform-wide analytics:
  - Quiz statistics
  - Attempt statistics
  - User activity timeline
  - Top performers
- REQ-ADM-009: Admin shall view proctoring violations summary
- REQ-ADM-010: Admin shall view violation logs with filters (date range, type, severity)

---

### 5. PROCTORING SYSTEM

#### Functional Requirements

**5.1 Tab Switch Detection**
- REQ-PROC-001: System shall monitor document.hidden property
- REQ-PROC-002: When tab switches away: System shall display warning banner
- REQ-PROC-003: System shall log violation with type = "tab_switch"
- REQ-PROC-004: System shall record timestamp and IP address
- REQ-PROC-005: System shall track violation count for current attempt

**5.2 Window Blur Detection**
- REQ-PROC-006: System shall monitor window blur event (window loses focus)
- REQ-PROC-007: On blur: System shall display warning modal with message
- REQ-PROC-008: System shall log violation with type = "window_blur"
- REQ-PROC-009: System shall increment violation counter
- REQ-PROC-010: System shall allow student to acknowledge and continue

**5.3 Developer Tools Prevention**
- REQ-PROC-011: System shall prevent opening Developer Tools via:
  - F12 key
  - Ctrl+Shift+I
  - Ctrl+Shift+C
  - Right-click context menu
  - Ctrl+Shift+J (console)
- REQ-PROC-012: System shall override console.log, console.warn, console.error
- REQ-PROC-013: On dev tools attempt: Log violation with type = "dev_tools"
- REQ-PROC-014: System shall display message "Developer tools not allowed"

**5.4 Right-Click Prevention**
- REQ-PROC-015: System shall disable right-click on quiz page
- REQ-PROC-016: System shall show tooltip "Right-click disabled"

**5.5 Fullscreen Enforcement** (Optional)
- REQ-PROC-017: System may request fullscreen mode during quiz
- REQ-PROC-018: System may log fullscreen exit as violation

**5.6 Violation Logging & Management**
- REQ-PROC-019: System shall log all violations with:
  - attempt_id (ForeignKey)
  - violation_type (tab_switch, window_blur, dev_tools, etc.)
  - timestamp
  - IP address
  - user_agent
- REQ-PROC-020: Violations shall be stored in ProctoringViolation model
- REQ-PROC-021: System shall query violation count for current attempt
- REQ-PROC-022: System shall display current violation count on quiz page

**5.7 Auto-Submission on Violations**
- REQ-PROC-023: When violation count reaches 3:
  - System shall auto-submit quiz
  - System shall set attempt_status = "auto_submitted"
  - System shall calculate and record final score
  - System shall redirect to results page
- REQ-PROC-024: System shall display message "Quiz auto-submitted due to violations"

**5.8 Violation Tracking in Results**
- REQ-PROC-025: Results page shall display violation summary:
  - Total violations during attempt
  - List of violations with timestamps
  - Violation types

---

### 6. QUIZ FEATURES

#### Functional Requirements

**6.1 Question Types**

**6.1.1 Multiple Choice (MCQ)**
- REQ-QUI-001: System shall support MCQ with 2-4 options
- REQ-QUI-002: Only one option marked as correct
- REQ-QUI-003: Display as radio buttons
- REQ-QUI-004: Support for images/media in question and options

**6.1.2 True/False**
- REQ-QUI-005: System shall support binary True/False questions
- REQ-QUI-006: Display as two radio buttons (True, False)
- REQ-QUI-007: One answer must be marked correct

**6.1.3 Short Answer**
- REQ-QUI-008: System shall support free-text short answer questions
- REQ-QUI-009: Display as text input field (no validation)
- REQ-QUI-010: Teachers provide reference answers only (manual grading)

**6.2 Question Ordering**
- REQ-QUI-011: System shall maintain question sequence
- REQ-QUI-012: Teachers shall optionally shuffle questions via quiz setting
- REQ-QUI-013: If shuffle enabled: Questions presented in random order to each student

**6.3 Question Features**
- REQ-QUI-014: Each question shall have associated marks
- REQ-QUI-015: System shall support question images/diagrams (via Pillow)
- REQ-QUI-016: System shall support optional explanations (after submission if review enabled)

---

### 7. SCORING & RESULTS

#### Functional Requirements

**7.1 Scoring Mechanism**
- REQ-SCO-001: System shall calculate score as: (Correct Answers / Total Questions) × 100
- REQ-SCO-002: For MCQ & True-False: Answer must match exactly
- REQ-SCO-003: For Short Answer: System records answer; teacher reviews
- REQ-SCO-004: Each correct answer = equal points (marks/question count)

**7.2 Pass/Fail Determination**
- REQ-SCO-005: System shall compare final_score with quiz.passing_score
- REQ-SCO-006: If score >= passing_score: Attempt status = "passed"
- REQ-SCO-007: If score < passing_score: Attempt status = "failed"

**7.3 Results Display**
- REQ-SCO-008: Results page shall display score (numerical and percentage)
- REQ-SCO-009: Results page shall display Pass/Fail status with color coding
- REQ-SCO-010: Results page shall show time spent calculation
- REQ-SCO-011: Results page shall show submission timestamp

---

### 8. DATABASE MODELS & SCHEMA

#### UserProfile Model
```python
- id: Primary Key
- user: OneToOne (Django User)
- role: CharField (choices: student, teacher, admin)
- roll_no: CharField (optional, unique)
- department: CharField
- created_at: DateTime
- updated_at: DateTime
```

#### Quiz Model
```python
- id: Primary Key
- title: CharField
- description: TextField (optional)
- created_by: ForeignKey (User/Teacher)
- duration_minutes: IntegerField
- passing_score: IntegerField (0-100)
- is_published: BooleanField (default=False)
- published_at: DateTime (nullable)
- shuffle_questions: BooleanField (default=False)
- allow_review: BooleanField (default=True)
- created_at: DateTime
- updated_at: DateTime
```

#### Question Model
```python
- id: Primary Key
- quiz: ForeignKey (Quiz)
- question_text: TextField
- question_type: CharField (choices: mcq, true_false, short_answer)
- marks: IntegerField
- image: ImageField (optional)
- order: IntegerField
- created_at: DateTime
- updated_at: DateTime
```

#### QuestionOption Model
```python
- id: Primary Key
- question: ForeignKey (Question)
- option_text: TextField
- is_correct: BooleanField
- order: IntegerField
- created_at: DateTime
```

#### QuizAttempt Model
```python
- id: Primary Key
- user: ForeignKey (Student)
- quiz: ForeignKey (Quiz)
- start_time: DateTime
- end_time: DateTime (nullable)
- score: FloatField (nullable)
- pass_fail: CharField (choices: passed, failed, pending)
- attempt_status: CharField (choices: in_progress, submitted, auto_submitted)
- time_spent_seconds: IntegerField (calculated)
- created_at: DateTime
- updated_at: DateTime
```

#### StudentAnswer Model
```python
- id: Primary Key
- attempt: ForeignKey (QuizAttempt)
- question: ForeignKey (Question)
- answer_text: TextField (student's response)
- is_correct: BooleanField (calculated at submission)
- marks_earned: FloatField
- answered_at: DateTime
```

#### ProctoringViolation Model
```python
- id: Primary Key
- attempt: ForeignKey (QuizAttempt)
- violation_type: CharField (choices: tab_switch, window_blur, dev_tools, right_click)
- timestamp: DateTime
- ip_address: GenericIPAddressField
- user_agent: TextField
- details: TextField (optional, extra info)
- created_at: DateTime
```

---

### 9. URL ROUTES

#### Authentication Routes
- POST/GET `/login/` - User login
- POST/GET `/register/` - User registration  
- GET `/logout/` - User logout
- GET `/dashboard/` - Role-based dashboard redirect

#### Student Routes
- GET `/attempt/student/` - Student dashboard
- GET/POST `/attempt/start/<quiz_id>/` - Start quiz attempt
- GET `/attempt/<attempt_id>/` - Quiz attempt interface
- POST `/attempt/<attempt_id>/save-answer/` - Save answer (AJAX)
- POST `/attempt/<attempt_id>/submit/` - Submit quiz (AJAX)
- GET `/attempt/<attempt_id>/results/` - View results

#### Teacher Routes
- GET `/quiz/teacher/` - Teacher dashboard
- GET/POST `/quiz/create/` - Create new quiz
- GET/POST `/quiz/<quiz_id>/edit/` - Edit quiz
- POST `/quiz/<quiz_id>/add-question/` - Add question (AJAX)
- POST `/quiz/<quiz_id>/publish/` - Publish quiz
- GET `/quiz/<quiz_id>/delete/` - Delete quiz
- GET `/quiz/<quiz_id>/results/` - View quiz results

#### Admin Routes
- GET `/quiz/admin/` - Admin dashboard
- GET `/admin/users/` - User management (Django admin)

#### Proctoring Routes
- POST `/proctoring/log-violation/` - Log violation (AJAX)
- GET `/proctoring/logs/<attempt_id>/` - Get violation logs (AJAX)

---

### 10. NON-FUNCTIONAL REQUIREMENTS

#### Performance (NFR-PERF)
- NFR-PERF-001: Page load time < 2 seconds
- NFR-PERF-002: AJAX requests < 500ms response time
- NFR-PERF-003: Database queries optimized with indexes on foreign keys
- NFR-PERF-004: Auto-save every 10 seconds (non-blocking)

#### Security (NFR-SEC)
- NFR-SEC-001: All passwords hashed using Django's default hasher (PBKDF2)
- NFR-SEC-002: CSRF protection enabled on all forms (Django CSRF tokens)
- NFR-SEC-003: Session timeout after 30 minutes of inactivity
- NFR-SEC-004: SQL injection prevention via Django ORM
- NFR-SEC-005: XSS prevention via Django template escaping
- NFR-SEC-006: Proctoring data encrypted at rest
- NFR-SEC-007: HTTPS required in production

#### Scalability (NFR-SCALE)
- NFR-SCALE-001: Support for 1000+ concurrent users
- NFR-SCALE-002: Database designed for 100K+ attempts
- NFR-SCALE-003: Static files served via CDN (Tailwind CSS)
- NFR-SCALE-004: Horizontal scaling possible via Gunicorn workers

#### Reliability (NFR-REL)
- NFR-REL-001: 99.5% uptime target
- NFR-REL-002: Automatic backups daily
- NFR-REL-003: Graceful error handling with user-friendly messages

#### Usability (NFR-USA)
- NFR-USA-001: Responsive design supporting mobile (375px+), tablet, desktop
- NFR-USA-002: Accessibility: WCAG 2.1 Level A compliance
- NFR-USA-003: Dark mode UI with high contrast (>4.5:1 ratio)
- NFR-USA-004: Intuitive navigation with breadcrumbs

#### Maintainability (NFR-MAINT)
- NFR-MAINT-001: Code follows Django best practices
- NFR-MAINT-001: Comprehensive documentation (README, docstrings)
- NFR-MAINT-003: Unit tests for critical functions
- NFR-MAINT-004: Clean separation of concerns (Models, Views, Templates)

---

### 11. USER INTERFACE DESIGN

#### Design System
- **Color Palette**: Navy (#0a0f1e), Blue (#3b82f6), Purple (#7c3aed), Green (#22c55e), Red (#ef4444)
- **Typography**: Syne (headings), Inter (body)
- **Components**: Glassmorphism cards, gradient buttons, smooth transitions
- **Responsiveness**: Mobile-first, breakpoints at 640px, 1024px, 1280px

#### Key Pages
1. **Login Page**: Form with email/username and password, "Create Account" link
2. **Registration Page**: Form with email, password, role selection, department
3. **Student Dashboard**: Bento grid with stats, pending/in-progress/completed sections
4. **Quiz Attempt Page**: Question display, timer, navigation grid, proctoring banner
5. **Results Page**: Score display, pass/fail status, question review, violation summary
6. **Teacher Dashboard**: Stats cards, quiz management table with actions
7. **Quiz Builder**: Quiz metadata form, dynamic question addition
8. **Admin Dashboard**: System stats, user management table

---

### 12. CONSTRAINTS & ASSUMPTIONS

#### Constraints
- CFN-001: Single server deployment (no load balancing)
- CFN-002: SQLite for development only (PostgreSQL for production)
- CFN-003: No support for multimedia (video/audio) questions
- CFN-004: Short answer grading is manual (no AI grading in MVP)
- CFN-005: Maximum 100 questions per quiz (recommended)
- CFN-006: Maximum 1000 concurrent quiz attempts

#### Assumptions
- ASM-001: Users have stable internet connection
- ASM-002: Browsers support ES6 JavaScript
- ASM-003: Users have JavaScript enabled
- ASM-004: Teachers will not create unlimited questions
- ASM-005: Students will not attempt to bypass proctoring with advanced tools

---

### 13. ACCEPTANCE CRITERIA

All requirements must be met for system acceptance:
1. All CRUD operations work without errors
2. Proctoring system correctly detects and logs violations
3. Scoring calculation matches specifications exactly
4. Auto-submit triggers after exactly 3 violations
5. Database integrity maintained after all operations
6. UI responsive on all target devices
7. No security vulnerabilities in code review
8. Performance tests pass (page load < 2s)
9. All user roles can complete their primary workflows
10. Error messages are clear and actionable

---

## INSTRUCTIONS FOR CLAUDE/AI ASSISTANT

Using all the information provided above, generate a **comprehensive Software Requirements Specification (SRS) document** with the following structure:

1. **Executive Summary** (200 words)
   - High-level overview of project goals and key features
   
2. **1. Introduction**
   - Purpose of SRS
   - Scope of the QuizTech Platform
   - Definitions, Acronyms, Abbreviations
   
3. **2. Overall Description**
   - Product Perspective and Context
   - Product Features Summary
   - User Classes and Characteristics
   - Operating Environment
   - Design and Implementation Constraints
   
4. **3. Specific Requirements**
   - 3.1 Functional Requirements (detailed by feature area)
   - 3.2 Non-Functional Requirements (Performance, Security, Scalability, etc.)
   - 3.3 Interface Requirements (User Interface, System Interface)
   - 3.4 Data Requirements (Database schema, data flow)
   
5. **4. System Architecture**
   - High-level architecture diagram (describe in text)
   - Technology stack justification
   - Component interactions
   
6. **5. Database Design**
   - Entity-Relationship Diagram (describe in text with ER notation)
   - Data models with field descriptions
   - Key constraints and relationships
   
7. **6. API & URL Routes**
   - All endpoints organized by module
   - HTTP methods and parameters
   - Expected responses
   
8. **7. User Workflows**
   - Student Quiz Attempt Workflow (detailed steps)
   - Teacher Quiz Creation Workflow (detailed steps)
   - Admin Management Workflow (detailed steps)
   
9. **8. Security & Proctoring**
   - Security measures and authentication
   - Proctoring system architecture
   - Violation detection mechanisms
   - Data protection measures
   
10. **9. UI/UX Design Guidelines**
    - Design system and color palette
    - Responsive design strategy
    - Key screen layouts
    
11. **10. Testing Strategy**
    - Unit testing approach
    - Integration testing scope
    - User acceptance testing criteria
    
12. **11. Deployment & Operations**
    - Deployment architecture
    - Environment configuration
    - Backup and recovery strategy
    
13. **12. Appendices**
    - Glossary of terms
    - References and documentation
    - Future enhancement possibilities

---

## DOCUMENT REQUIREMENTS

- **Format**: Professional markdown with proper heading hierarchy
- **Length**: 20,000-25,000 words (comprehensive)
- **Style**: Formal, technical, suitable for stakeholders and developers
- **Diagrams**: Include ASCII diagrams or describe visual elements in text
- **Completeness**: No section should be left empty or with placeholder text
- **Traceability**: Each requirement should be uniquely labeled (REQ-XXX-001 format)
- **Clarity**: Complex concepts should be explained clearly with examples

---

## OUTPUT FORMAT

Return the complete SRS document as a single, well-structured markdown file ready for printing or conversion to PDF.
