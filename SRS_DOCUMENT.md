# Software Requirements Specification (SRS)
## QuizTech - AI-Based Online Quiz Platform with Proctoring

---

## Executive Summary

**QuizTech** is a comprehensive, Django-based online examination platform designed to revolutionize how educational institutions conduct assessments. The platform provides a secure, proctored environment for students to take quizzes while empowering teachers with intuitive tools to create, manage, and analyze assessments. Built with modern technology and user-centric design principles, QuizTech addresses the critical need for remote examination solutions with robust anti-cheating capabilities and detailed performance analytics.

The system supports three primary user roles: **Students** take quizzes in a monitored environment, **Teachers** design and manage assessments with multiple question types, and **Administrators** oversee the entire platform including user management and system health. Key features include real-time proctoring with violation detection and logging, auto-save functionality to prevent data loss, comprehensive scoring mechanisms, and a premium glassmorphism UI with dark mode for enhanced user experience. The platform is engineered for scalability, security, and reliability, supporting 1000+ concurrent users with high-performance database operations and graceful error handling.

---

## 1. Introduction

### 1.1 Purpose

This Software Requirements Specification (SRS) document defines the functional and non-functional requirements for the QuizTech platform. It serves as a comprehensive reference for system architects, developers, project managers, and stakeholders, ensuring a shared understanding of system scope, capabilities, and constraints.

### 1.2 Scope

QuizTech is a web-based examination platform built on Django 5.1.4 with the following scope:

**In Scope:**
- User authentication and role-based authorization (Student, Teacher, Admin)
- Quiz creation with multiple question types (MCQ, True/False, Short Answer)
- Quiz attempt interface with real-time monitoring and timer
- Proctoring system with violation detection (tab switching, window blur, developer tools, right-click)
- Automated scoring and pass/fail determination
- Results display with review capabilities
- Teacher analytics and performance tracking
- Admin dashboard with system monitoring
- Auto-save functionality for student answers
- Database operations with SQLite (development) / PostgreSQL (production)

**Out of Scope:**
- AI-based auto-grading for short answer questions (manual review only in MVP)
- Multimedia support (video/audio questions)
- Load balancing and distributed deployment
- Mobile application (web-responsive only)
- Advanced proctoring features (facial recognition, audio monitoring)
- Third-party learning management system (LMS) integration

### 1.3 Definitions, Acronyms, and Abbreviations

| Term | Definition |
|------|-----------|
| **SRS** | Software Requirements Specification |
| **MVP** | Minimum Viable Product |
| **CRUD** | Create, Read, Update, Delete |
| **AJAX** | Asynchronous JavaScript and XML |
| **MCQ** | Multiple Choice Question |
| **UI/UX** | User Interface / User Experience |
| **CSRF** | Cross-Site Request Forgery |
| **SQL** | Structured Query Language |
| **ORM** | Object-Relational Mapping |
| **API** | Application Programming Interface |
| **REST** | Representational State Transfer |
| **HTTP** | HyperText Transfer Protocol |
| **JSON** | JavaScript Object Notation |
| **XSS** | Cross-Site Scripting |
| **PBKDF2** | Password-Based Key Derivation Function 2 |
| **CDN** | Content Delivery Network |
| **REQ** | Requirement identifier |
| **NFR** | Non-Functional Requirement |

---

## 2. Overall Description

### 2.1 Product Perspective

QuizTech operates as a standalone, self-contained web application accessible through standard web browsers. It does not require integration with external systems in the MVP version but is architected to support future LMS integration through API endpoints.

**System Context:**
- Users access the platform via web browsers (Chrome, Firefox, Safari, Edge)
- Server-side processing managed by Django application server
- Database operations handled through Django ORM
- Real-time client-side monitoring via JavaScript for proctoring
- Session management through Django's built-in authentication

### 2.2 Product Features Summary

**Core Feature Pillars:**

1. **Authentication & User Management**
   - Email/password registration with role selection
   - Session-based login with secure cookie handling
   - Role-based dashboard redirection
   - User profile management

2. **Student Features**
   - Personalized dashboard with statistics and quiz navigation
   - Quiz attempt interface with question navigation
   - Real-time countdown timer with visual indicators
   - Auto-save functionality for answers
   - Results display with review capabilities
   - Attempt history tracking

3. **Teacher Features**
   - Intuitive quiz builder with metadata configuration
   - Dynamic question management (add, edit, delete)
   - Support for multiple question types
   - Quiz publishing workflow
   - Comprehensive analytics and results visualization
   - Individual student attempt review

4. **Administrator Features**
   - System-wide dashboard with key metrics
   - User management with filters and controls
   - Proctoring violation monitoring
   - Platform analytics and reporting

5. **Proctoring System**
   - Tab switch and window blur detection
   - Developer tools prevention
   - Right-click context menu disabling
   - Violation logging with timestamps and IP tracking
   - Auto-submission on repeated violations

### 2.3 User Classes and Characteristics

**Student Users**
- Educational background: High school to university level
- Technical proficiency: Moderate (comfortable with web applications)
- Primary goals: Complete quizzes successfully, review results
- Expected frequency: Multiple quiz attempts per term
- Device preference: Desktop/laptop primary, tablet secondary
- Time sensitivity: Real-time timer monitoring required

**Teacher Users**
- Educational background: Subject matter experts
- Technical proficiency: Moderate (need intuitive interfaces)
- Primary goals: Create assessments, monitor student performance
- Expected frequency: Quiz creation on demand, periodic analytics review
- Device preference: Desktop primary
- Requirements: Detailed analytics and reporting

**Administrator Users**
- Technical background: System administrators/IT staff
- Technical proficiency: High
- Primary goals: System monitoring, user management, security
- Expected frequency: Daily monitoring, periodic maintenance
- Device preference: Desktop
- Requirements: System-wide visibility, audit trails

### 2.4 Operating Environment

**Hardware:**
- Server: x86-64 processor, minimum 4GB RAM (development), 8GB+ (production)
- Storage: SSD recommended for database performance
- Network: Stable internet connectivity, minimum 5 Mbps bandwidth

**Software:**
- Operating System: Linux (Ubuntu 20.04+) recommended for production
- Python: 3.8 or higher
- Database: SQLite 3.x (development), PostgreSQL 12+ (production)
- Web Server: Gunicorn + Nginx (production)
- Browser Support: Modern browsers (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+)
- JavaScript: ES6+ support required

**Network Requirements:**
- HTTPS/TLS 1.2+ for secure communication
- HTTPS mandatory in production environment
- Session cookies with Secure and HttpOnly flags
- CORS configuration for API endpoints

### 2.5 Design and Implementation Constraints

**Technical Constraints:**
- Single server deployment (no load balancing in MVP)
- Maximum 100 questions per quiz (recommended)
- Maximum 1000 concurrent quiz attempts
- SQLite limitations (read/write concurrency) require PostgreSQL in production
- File upload size limit: 5MB per image

**Business Constraints:**
- Manual short-answer grading (no AI auto-grading)
- No multimedia support (images only)
- No integration with third-party LMS in MVP
- Limited proctoring to browser-based detection only

**Architectural Constraints:**
- Django template system (server-side rendering)
- Stateful session management (Django sessions)
- No caching layer initially (can be added with Redis)
- JavaScript-dependent for client-side proctoring (requires JS enabled)

---

## 3. Specific Requirements

### 3.1 Functional Requirements

#### 3.1.1 User Management & Authentication

**Registration Process (REQ-AUTH-001 to REQ-AUTH-006)**

| Requirement ID | Description | Details |
|---|---|---|
| REQ-AUTH-001 | User registration | Users can register with email and password |
| REQ-AUTH-002 | Password validation | Minimum 8 characters, mixed case recommended |
| REQ-AUTH-003 | Role selection | Required during registration (Student/Teacher) |
| REQ-AUTH-004 | Duplicate prevention | System prevents duplicate email registrations |
| REQ-AUTH-005 | Profile creation | Automatic UserProfile creation with role, roll_no, department |
| REQ-AUTH-006 | Optional fields | Roll number optional, department required |

**Login Process (REQ-AUTH-007 to REQ-AUTH-011)**

- REQ-AUTH-007: Email/username and password authentication
- REQ-AUTH-008: Session establishment after successful authentication
- REQ-AUTH-009: Role-based dashboard redirection
- REQ-AUTH-010: Clear error messages for invalid credentials
- REQ-AUTH-011: Failed login attempt logging for security audits

**Logout (REQ-AUTH-012 to REQ-AUTH-014)**

- REQ-AUTH-012: User session termination
- REQ-AUTH-013: Session cookie clearing
- REQ-AUTH-014: Redirect to login page post-logout

**User Profiles (REQ-AUTH-015 to REQ-AUTH-017)**

- REQ-AUTH-015: Maintain UserProfile with role, roll_no, department
- REQ-AUTH-016: Allow users to view profile information
- REQ-AUTH-017: Allow profile updates excluding role modification

#### 3.1.2 Student Features

**Student Dashboard (REQ-STU-001 to REQ-STU-005)**

The student dashboard utilizes a bento grid layout displaying:

- **Statistics Cards:**
  - REQ-STU-001: Bento grid layout implementation
  - REQ-STU-002: Statistics showing total attempts, average score, available quizzes, passed quizzes

- **Quiz Sections:**
  - REQ-STU-003: Pending Quizzes (title, duration, start button)
  - REQ-STU-004: In-Progress Quizzes (title, time remaining, continue button)
  - REQ-STU-005: Completed Quizzes (title, score, pass/fail status, review link)

**Quiz Attempt Interface (REQ-STU-006 to REQ-STU-021)**

- REQ-STU-006: Quiz initiation on "Start Quiz" click
- REQ-STU-007: QuizAttempt record creation with "in_progress" status
- REQ-STU-008: Display current question with number, text, marks, type indicator
- REQ-STU-009: MCQ/True-False options as radio buttons
- REQ-STU-010: Short answer input as text field
- REQ-STU-011: Countdown timer displaying remaining time
- REQ-STU-012: Timer updates every 1 second
- REQ-STU-013: Timer color changes (Green >5min, Yellow 2-5min, Red <2min)
- REQ-STU-014: Warning notification at <1 minute remaining
- REQ-STU-015: Question navigation grid with visited/answered status
- REQ-STU-016: Navigation via grid, Previous/Next buttons
- REQ-STU-017: Auto-save every 10 seconds on changes
- REQ-STU-018: AJAX POST to /attempt/save_answer/
- REQ-STU-019: Non-intrusive auto-save (no quiz interruption)
- REQ-STU-020: "Saving..." indicator display
- REQ-STU-021: Manual save on question navigation

**Quiz Submission (REQ-STU-022 to REQ-STU-028)**

- REQ-STU-022: Submit button visible on last question
- REQ-STU-023: Confirmation modal before submission
- REQ-STU-024: Auto-submission when time expires
- REQ-STU-025: Auto-submission after 3 proctoring violations
- REQ-STU-026: Score calculation: (Correct Answers / Total Questions) × 100
- REQ-STU-027: Pass/Fail determination based on passing_score threshold
- REQ-STU-028: Record submission timestamp and time spent

**Results & Review (REQ-STU-029 to REQ-STU-034)**

- REQ-STU-029: Results page display after submission
- REQ-STU-030: Results show score (numerical/percentage), pass/fail badge, time spent, timestamp
- REQ-STU-031: Review enabled if allow_review = true
- REQ-STU-032: Review displays question text, student answer, correct answer, marks earned
- REQ-STU-033: Violation summary showing total violations, types, timestamps
- REQ-STU-034: "Back to Dashboard" button

**Quiz History (REQ-STU-035 to REQ-STU-037)**

- REQ-STU-035: Maintain attempt history for each student
- REQ-STU-036: View all past attempts with scores and dates
- REQ-STU-037: Re-view completed attempt results

#### 3.1.3 Teacher Features

**Teacher Dashboard (REQ-TEA-001 to REQ-TEA-002)**

- REQ-TEA-001: Statistics display (total created, published, total attempts, average performance)
- REQ-TEA-002: Quiz management table with title, questions count, duration, passing score, status, creation date, actions

**Quiz Creation (REQ-TEA-003 to REQ-TEA-008)**

- REQ-TEA-003: "Create New Quiz" button functionality
- REQ-TEA-004: Quiz builder form with title, description, duration, passing score, shuffle toggle, review toggle
- REQ-TEA-005: Required field validation
- REQ-TEA-006: Quiz record creation with status = "draft"
- REQ-TEA-007: created_by assignment to current teacher
- REQ-TEA-008: Unique quiz_id generation

**Question Management (REQ-TEA-009 to REQ-TEA-018)**

- REQ-TEA-009: Add questions via modal
- REQ-TEA-010: Modal fields: question text, type dropdown, marks, optional image
- REQ-TEA-011: MCQ with 2-4 options, correct answer selection, all options required
- REQ-TEA-012: True-False with auto-generated options
- REQ-TEA-013: Short Answer with reference answer and marking criteria
- REQ-TEA-014: Validation for at least one option
- REQ-TEA-015: Validation for marked correct answer
- REQ-TEA-016: AJAX POST question save
- REQ-TEA-017: Display saved question in quiz
- REQ-TEA-018: Track question order/sequence

**Question Editing & Deletion (REQ-TEA-019 to REQ-TEA-024)**

- REQ-TEA-019: Edit question via edit icon
- REQ-TEA-020: Pre-filled edit modal with question data
- REQ-TEA-021: Update question and all options
- REQ-TEA-022: Delete question via delete icon
- REQ-TEA-023: Confirmation before deletion
- REQ-TEA-024: Remove all answers referencing deleted question

**Quiz Publishing (REQ-TEA-025 to REQ-TEA-030)**

- REQ-TEA-025: Publish quiz via "Publish" button
- REQ-TEA-026: Pre-publication validation (at least 1 question, required fields, duration >0, passing score ≤100)
- REQ-TEA-027: Confirmation modal display
- REQ-TEA-028: Set quiz status = "published"
- REQ-TEA-029: Set published_at timestamp
- REQ-TEA-030: Published quizzes visible to students

**Quiz Analytics & Results (REQ-TEA-031 to REQ-TEA-035)**

- REQ-TEA-031: View quiz results button
- REQ-TEA-032: Results display with total attempts, pass rate %, average score %, highest/lowest scores
- REQ-TEA-033: Question-wise analysis (correct answer %, most selected option, difficulty indicator)
- REQ-TEA-034: Individual student attempt details access
- REQ-TEA-035: Attempt view showing student name, submission timestamp, time spent, score, Q&A review

**Quiz Management (REQ-TEA-036 to REQ-TEA-039)**

- REQ-TEA-036: Edit quiz settings
- REQ-TEA-037: Delete quiz with confirmation
- REQ-TEA-038: Cascade-delete attempts and answers on quiz deletion
- REQ-TEA-039: Unpublish quiz (soft delete)

#### 3.1.4 Admin Features

**Admin Dashboard (REQ-ADM-001 to REQ-ADM-002)**

- REQ-ADM-001: System statistics (total users, active students, active teachers, total quizzes, total attempts, system health)
- REQ-ADM-002: User management table with username, email, role, department, status, actions

**User Management (REQ-ADM-003 to REQ-ADM-007)**

- REQ-ADM-003: View all users with filters (by role, department, status)
- REQ-ADM-004: View user profile details
- REQ-ADM-005: Deactivate user account
- REQ-ADM-006: Reactivate deactivated accounts
- REQ-ADM-007: Reset user password

**System Monitoring (REQ-ADM-008 to REQ-ADM-010)**

- REQ-ADM-008: Platform-wide analytics (quiz statistics, attempt statistics, user activity timeline, top performers)
- REQ-ADM-009: Proctoring violations summary
- REQ-ADM-010: Violation logs with filters (date range, type, severity)

#### 3.1.5 Proctoring System

**Tab Switch Detection (REQ-PROC-001 to REQ-PROC-005)**

- REQ-PROC-001: Monitor document.hidden property
- REQ-PROC-002: Display warning banner on tab switch
- REQ-PROC-003: Log violation with type = "tab_switch"
- REQ-PROC-004: Record timestamp and IP address
- REQ-PROC-005: Track violation count for current attempt

**Window Blur Detection (REQ-PROC-006 to REQ-PROC-010)**

- REQ-PROC-006: Monitor window blur event
- REQ-PROC-007: Display warning modal on blur
- REQ-PROC-008: Log violation with type = "window_blur"
- REQ-PROC-009: Increment violation counter
- REQ-PROC-010: Allow student acknowledgment and continuation

**Developer Tools Prevention (REQ-PROC-011 to REQ-PROC-014)**

- REQ-PROC-011: Prevent opening via F12, Ctrl+Shift+I, Ctrl+Shift+C, right-click, Ctrl+Shift+J
- REQ-PROC-012: Override console methods (log, warn, error)
- REQ-PROC-013: Log violation with type = "dev_tools"
- REQ-PROC-014: Display "Developer tools not allowed" message

**Right-Click Prevention (REQ-PROC-015 to REQ-PROC-016)**

- REQ-PROC-015: Disable right-click on quiz page
- REQ-PROC-016: Show "Right-click disabled" tooltip

**Violation Logging & Management (REQ-PROC-019 to REQ-PROC-022)**

- REQ-PROC-019: Log violations with attempt_id, violation_type, timestamp, IP address, user_agent, details
- REQ-PROC-020: Store violations in ProctoringViolation model
- REQ-PROC-021: Query violation count for current attempt
- REQ-PROC-022: Display current violation count on quiz page

**Auto-Submission on Violations (REQ-PROC-023 to REQ-PROC-024)**

- REQ-PROC-023: On 3rd violation: auto-submit quiz, set attempt_status = "auto_submitted", calculate score, redirect to results
- REQ-PROC-024: Display "Quiz auto-submitted due to violations" message

**Violation Tracking in Results (REQ-PROC-025)**

- REQ-PROC-025: Results display total violations, violation list with timestamps, violation types

#### 3.1.6 Quiz Features

**Question Types (REQ-QUI-001 to REQ-QUI-010)**

- REQ-QUI-001: MCQ support with 2-4 options
- REQ-QUI-002: Only one correct option per MCQ
- REQ-QUI-003: MCQ display as radio buttons
- REQ-QUI-004: Image support in questions and options
- REQ-QUI-005: True/False binary support
- REQ-QUI-006: True/False display as two radio buttons
- REQ-QUI-007: One correct answer for True/False
- REQ-QUI-008: Short answer free-text support
- REQ-QUI-009: Short answer display as text input
- REQ-QUI-010: Teachers provide reference answers (manual grading)

**Question Ordering (REQ-QUI-011 to REQ-QUI-013)**

- REQ-QUI-011: Maintain question sequence
- REQ-QUI-012: Optional question shuffling via quiz setting
- REQ-QUI-013: Random question order per student if shuffle enabled

**Question Features (REQ-QUI-014 to REQ-QUI-016)**

- REQ-QUI-014: Associated marks per question
- REQ-QUI-015: Image/diagram support via Pillow
- REQ-QUI-016: Optional explanations after submission if review enabled

#### 3.1.7 Scoring & Results

**Scoring Mechanism (REQ-SCO-001 to REQ-SCO-004)**

- REQ-SCO-001: Score calculation: (Correct Answers / Total Questions) × 100
- REQ-SCO-002: MCQ & True-False: Exact answer match required
- REQ-SCO-003: Short Answer: Teacher review required
- REQ-SCO-004: Equal points per correct answer

**Pass/Fail Determination (REQ-SCO-005 to REQ-SCO-007)**

- REQ-SCO-005: Compare final_score with quiz.passing_score
- REQ-SCO-006: Score ≥ passing_score = "passed"
- REQ-SCO-007: Score < passing_score = "failed"

**Results Display (REQ-SCO-008 to REQ-SCO-011)**

- REQ-SCO-008: Display score (numerical and percentage)
- REQ-SCO-009: Display pass/fail status with color coding
- REQ-SCO-010: Show time spent calculation
- REQ-SCO-011: Show submission timestamp

### 3.2 Non-Functional Requirements

#### Performance (NFR-PERF)

| Requirement | Specification |
|---|---|
| NFR-PERF-001 | Page load time < 2 seconds |
| NFR-PERF-002 | AJAX requests < 500ms response time |
| NFR-PERF-003 | Database indexes on foreign keys |
| NFR-PERF-004 | Auto-save every 10 seconds (non-blocking) |
| NFR-PERF-005 | Image compression (Pillow) for uploads |
| NFR-PERF-006 | Database query optimization using select_related/prefetch_related |

#### Security (NFR-SEC)

| Requirement | Specification |
|---|---|
| NFR-SEC-001 | Passwords hashed with Django PBKDF2 |
| NFR-SEC-002 | CSRF protection on all forms |
| NFR-SEC-003 | Session timeout after 30 minutes inactivity |
| NFR-SEC-004 | SQL injection prevention via Django ORM |
| NFR-SEC-005 | XSS prevention via template escaping |
| NFR-SEC-006 | Proctoring data encrypted at rest |
| NFR-SEC-007 | HTTPS required in production |
| NFR-SEC-008 | Secure cookies (HttpOnly, Secure flags) |
| NFR-SEC-009 | CORS headers configured appropriately |
| NFR-SEC-010 | Input validation on all form submissions |

#### Scalability (NFR-SCALE)

| Requirement | Specification |
|---|---|
| NFR-SCALE-001 | Support for 1000+ concurrent users |
| NFR-SCALE-002 | Database designed for 100K+ attempts |
| NFR-SCALE-003 | Static files served via CDN (Tailwind CSS) |
| NFR-SCALE-004 | Horizontal scaling via Gunicorn workers |
| NFR-SCALE-005 | PostgreSQL connection pooling |
| NFR-SCALE-006 | Database replication capability |

#### Reliability (NFR-REL)

| Requirement | Specification |
|---|---|
| NFR-REL-001 | 99.5% uptime target |
| NFR-REL-002 | Automatic daily backups |
| NFR-REL-003 | Graceful error handling with user messages |
| NFR-REL-004 | Transaction rollback on critical failures |
| NFR-REL-005 | Logging of all system errors |
| NFR-REL-006 | Recovery point objective (RPO): 1 hour |

#### Usability (NFR-USA)

| Requirement | Specification |
|---|---|
| NFR-USA-001 | Responsive design (mobile 375px+, tablet, desktop) |
| NFR-USA-002 | WCAG 2.1 Level A accessibility compliance |
| NFR-USA-003 | Dark mode UI with >4.5:1 contrast ratio |
| NFR-USA-004 | Intuitive navigation with breadcrumbs |
| NFR-USA-005 | Clear error messages and form validation |
| NFR-USA-006 | Consistent UI patterns across pages |

#### Maintainability (NFR-MAINT)

| Requirement | Specification |
|---|---|
| NFR-MAINT-001 | Django best practices adherence |
| NFR-MAINT-002 | Comprehensive documentation (README, docstrings) |
| NFR-MAINT-003 | Unit tests for critical functions |
| NFR-MAINT-004 | Clean separation of concerns (MVC) |
| NFR-MAINT-005 | Code comments for complex logic |
| NFR-MAINT-006 | Version control with meaningful commits |

### 3.3 Interface Requirements

#### User Interface Requirements

**Login Page (REQ-UI-LOGIN)**
- Email/username input field with validation
- Password input field with masked text
- "Remember Me" checkbox (optional)
- "Forgot Password" link
- "Create Account" link to registration
- Error message display area
- Responsive layout with glassmorphism design
- Dark mode support with high contrast

**Registration Page (REQ-UI-REG)**
- Email input with duplicate check
- Password input with strength indicator
- Confirm password field
- Role selection radio buttons (Student/Teacher)
- Department dropdown selection
- Roll number optional field
- Terms & conditions checkbox
- Submit and "Already have account?" link
- Real-time form validation

**Student Dashboard (REQ-UI-STU-DASH)**
- Bento grid layout with 4-6 tiles
- Statistics cards showing key metrics
- Pending quizzes section with grid/list view
- In-progress quizzes with timer display
- Completed quizzes with score badges
- Profile dropdown in header
- Logout button
- Responsive breakpoints: 640px, 1024px, 1280px

**Quiz Attempt Page (REQ-UI-QUIZ-ATTEMPT)**
- Question display area (60% width on desktop)
- Countdown timer with color-coded display
- Navigation grid sidebar (question numbers, status indicators)
- Previous/Next navigation buttons
- Question progress indicator
- Violation count badge (if any)
- Warning banners for proctoring events
- Auto-save indicator
- Submit button (on last question)
- Responsive stacking on mobile

**Results Page (REQ-UI-RESULTS)**
- Large score display (numerical and percentage)
- Pass/Fail status badge (green/red)
- Time spent display
- Submission timestamp
- Violation summary section
- Question review section (if allowed)
- "Back to Dashboard" button
- Print-friendly styling

**Teacher Dashboard (REQ-UI-TEA-DASH)**
- Statistics cards (quizzes created, published, attempts, avg performance)
- Quiz management table with sorting/filtering
- "Create New Quiz" button
- Quiz row actions (Edit, View Results, Delete)
- Published/Draft status indicators
- Responsive table with mobile-friendly view

**Quiz Builder (REQ-UI-QUIZ-BUILDER)**
- Quiz metadata form (title, description, duration, passing score, toggles)
- Add Question button
- Question list with edit/delete controls
- Question modal with type-specific fields
- Preview button
- Publish button
- Save draft button
- Back button

**Admin Dashboard (REQ-UI-ADMIN-DASH)**
- System statistics cards
- User management table with filters
- User actions (View, Edit, Deactivate)
- Proctoring violation logs
- Analytics charts (attempt trends, pass rates)
- Export functionality

#### System Interface Requirements

**API Response Format:**
- All responses in JSON format
- Standard HTTP status codes
- Error responses with error codes and messages
- Pagination support for list endpoints
- CORS headers for cross-origin requests

**Data Format Standards:**
- Date/Time: ISO 8601 format (YYYY-MM-DDTHH:MM:SSZ)
- Decimal: 2 decimal places for scores
- Boolean: true/false (lowercase)
- Null values: null (not empty strings)

### 3.4 Data Requirements

#### Data Storage

**User Data:**
- Encrypted password hashes
- Session tokens
- IP address logs for failed login attempts
- User activity timestamps

**Quiz Data:**
- Quiz metadata (title, description, duration, passing score)
- Question content with associated marks
- Question options with correct answer marking
- Question ordering and shuffle settings

**Attempt Data:**
- Start time, end time, duration
- Scores (both numerical and percentage)
- Pass/fail status
- Individual question answers
- Answer submission timestamps

**Proctoring Data:**
- Violation type and timestamp
- IP address and user agent
- Violation details and context
- Violation count per attempt

#### Data Retention Policy

- User accounts: Retained indefinitely (with soft delete option)
- Quiz data: Retained for academic year + 2 years
- Attempt history: Retained for 7 years (compliance requirement)
- Violation logs: Retained for 1 year
- Session data: Cleared after 30 minutes inactivity
- Temporary files: Cleaned up daily

#### Data Security

- Database encryption at rest (PostgreSQL native or application-level)
- HTTPS for data in transit
- Password hashing with PBKDF2 (Django default, 100,000+ iterations)
- Session token generation using Django's secure random generator
- No sensitive data in logs (passwords, tokens masked)
- Regular backups with encryption

---

## 4. System Architecture

### 4.1 High-Level Architecture

**Layered Architecture:**

```
┌─────────────────────────────────────────────┐
│         Presentation Layer (UI)              │
│  HTML Templates, CSS, JavaScript             │
│  Glassmorphism Design, Dark Mode             │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│       Business Logic Layer (Django)          │
│  Views, Forms, Templates Tags                │
│  Authentication, Authorization               │
├──────────────────────────────────────────────┤
│  Proctoring Services, Scoring Engine         │
│  Quiz & Attempt Management                   │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│     Data Access Layer (Django ORM)           │
│  Models, Migrations, Queryset Builders      │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│        Database Layer (PostgreSQL/SQLite)    │
│  Relational Data Storage, Indexes            │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│       Client-Side Scripts (JavaScript)       │
│  Proctoring Detection, Auto-save             │
│  Real-time Timer, AJAX Requests              │
└─────────────────────────────────────────────┘
```

### 4.2 Technology Stack Justification

| Component | Technology | Justification |
|-----------|-----------|---|
| Backend Framework | Django 5.1.4 | Mature, batteries-included, ORM, security features, large community |
| Language | Python 3.8+ | Readable, extensive libraries, rapid development, strong typing support |
| Database | PostgreSQL | Scalable, ACID compliance, advanced features, production-ready |
| Frontend | Django Templates | Server-side rendering, CSRF protection, no build complexity |
| CSS | Tailwind CSS | Utility-first, responsive, modern design, CDN delivery |
| JavaScript | Vanilla ES6+ | No dependencies, lightweight, sufficient for proctoring needs |
| Image Processing | Pillow | Python-native, efficient, supports multiple formats |
| Web Server | Gunicorn | WSGI-compatible, multi-worker support, production-ready |
| Reverse Proxy | Nginx | High performance, load distribution, static file serving |
| Authentication | Django Session | Built-in, secure, familiar to Django developers |
| CSRF Protection | Django CSRF | Built-in, session-based, industry standard |

### 4.3 Component Interactions

**User Request Flow:**

```
Student Opens Quiz Page
         │
         ▼
User Authentication Middleware
         │
    ┌────┴────┐
    │          │
    ▼ Authorized     ▼ Unauthorized
View Handler    Redirect to Login
    │
    ▼
Load Quiz & Attempt Data (ORM)
    │
    ├─▶ Render Quiz Template
    │   │
    │   ▼
    │   Return HTML + JavaScript
    │
    ▼
Client-Side Initialization
    │
    ├─▶ Initialize Proctoring
    ├─▶ Start Timer
    ├─▶ Setup Event Listeners
    │
    ▼
Student Interacts with Quiz
    │
    ├─▶ Answer Question
    │   │
    │   ▼
    │   Auto-save via AJAX (every 10 sec)
    │
    ├─▶ Navigate Questions
    ├─▶ Monitor for Violations
    │   │
    │   ├─▶ Tab Switch? ─▶ Log Violation ─▶ Increment Counter
    │   ├─▶ Window Blur? ─▶ Log Violation ─▶ Increment Counter
    │   └─▶ Dev Tools? ─▶ Log Violation ─▶ Check if ≥3
    │
    ├─▶ Counter ≥3? ─▶ Auto-Submit
    │   │
    │   ▼
    │   Calculate Score
    │   Determine Pass/Fail
    │   Create Results
    │
    ▼
Submit Quiz
    │
    ├─▶ Final Save of All Answers
    ├─▶ Score Calculation
    ├─▶ Results Generation
    │
    ▼
Display Results Page
    │
    ├─▶ Show Score & Status
    ├─▶ Display Violation Summary
    ├─▶ Offer Review (if enabled)
```

---

## 5. Database Design

### 5.1 Entity-Relationship Model

**ER Diagram (Text Notation):**

```
USERS (Django Built-in)
├── id (PK)
├── username
├── email
├── password
├── first_name
├── last_name
└── is_active

USERPROFILE
├── id (PK)
├── user_id (FK→USERS) [UNIQUE]
├── role (ENUM: student, teacher, admin)
├── roll_no (NULLABLE, UNIQUE)
├── department
├── created_at
└── updated_at

QUIZ
├── id (PK)
├── title
├── description
├── created_by_id (FK→USERS/Teacher)
├── duration_minutes
├── passing_score
├── is_published
├── published_at (NULLABLE)
├── shuffle_questions
├── allow_review
├── created_at
└── updated_at

QUESTION
├── id (PK)
├── quiz_id (FK→QUIZ)
├── question_text
├── question_type (ENUM: mcq, true_false, short_answer)
├── marks
├── image (NULLABLE)
├── order
├── created_at
└── updated_at

QUESTIONOPTION
├── id (PK)
├── question_id (FK→QUESTION)
├── option_text
├── is_correct
├── order
└── created_at

QUIZATTEMPT
├── id (PK)
├── user_id (FK→USERS/Student)
├── quiz_id (FK→QUIZ)
├── start_time
├── end_time (NULLABLE)
├── score (NULLABLE, 0-100)
├── pass_fail (ENUM: passed, failed, pending)
├── attempt_status (ENUM: in_progress, submitted, auto_submitted)
├── time_spent_seconds
├── created_at
└── updated_at

STUDENTANSWER
├── id (PK)
├── attempt_id (FK→QUIZATTEMPT)
├── question_id (FK→QUESTION)
├── answer_text
├── is_correct
├── marks_earned
├── answered_at
└── updated_at

PROCTORINGVIOLATION
├── id (PK)
├── attempt_id (FK→QUIZATTEMPT)
├── violation_type (ENUM: tab_switch, window_blur, dev_tools, right_click)
├── timestamp
├── ip_address
├── user_agent
├── details (NULLABLE)
└── created_at
```

### 5.2 Data Models with Field Descriptions

#### UserProfile Model

```python
class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('admin', 'Administrator'),
    ]
    
    id = AutoField(primary_key=True)
    user = OneToOneField(User, on_delete=models.CASCADE)
    role = CharField(max_length=10, choices=ROLE_CHOICES)
    roll_no = CharField(max_length=50, null=True, blank=True, unique=True)
    department = CharField(max_length=100)
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.email} - {self.role}"
    
    class Meta:
        db_table = 'userprofile'
        indexes = [
            Index(fields=['user']),
            Index(fields=['role']),
        ]
```

#### Quiz Model

```python
class Quiz(models.Model):
    id = AutoField(primary_key=True)
    title = CharField(max_length=200)
    description = TextField(blank=True)
    created_by = ForeignKey(User, on_delete=models.CASCADE, related_name='quizzes')
    duration_minutes = IntegerField(validators=[MinValueValidator(1)])
    passing_score = IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    is_published = BooleanField(default=False)
    published_at = DateTimeField(null=True, blank=True)
    shuffle_questions = BooleanField(default=False)
    allow_review = BooleanField(default=True)
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        db_table = 'quiz'
        ordering = ['-created_at']
        indexes = [
            Index(fields=['created_by']),
            Index(fields=['is_published']),
        ]
```

#### Question Model

```python
class Question(models.Model):
    TYPE_CHOICES = [
        ('mcq', 'Multiple Choice'),
        ('true_false', 'True/False'),
        ('short_answer', 'Short Answer'),
    ]
    
    id = AutoField(primary_key=True)
    quiz = ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    question_text = TextField()
    question_type = CharField(max_length=20, choices=TYPE_CHOICES)
    marks = IntegerField(validators=[MinValueValidator(1)])
    image = ImageField(upload_to='question_images/', null=True, blank=True)
    order = IntegerField()
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Q{self.order}: {self.question_text[:50]}"
    
    class Meta:
        db_table = 'question'
        ordering = ['quiz', 'order']
        indexes = [
            Index(fields=['quiz']),
        ]
```

#### QuestionOption Model

```python
class QuestionOption(models.Model):
    id = AutoField(primary_key=True)
    question = ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    option_text = TextField()
    is_correct = BooleanField(default=False)
    order = IntegerField()
    created_at = DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.question}: {self.option_text[:30]}"
    
    class Meta:
        db_table = 'questionoption'
        ordering = ['question', 'order']
        indexes = [
            Index(fields=['question']),
        ]
```

#### QuizAttempt Model

```python
class QuizAttempt(models.Model):
    STATUS_CHOICES = [
        ('in_progress', 'In Progress'),
        ('submitted', 'Submitted'),
        ('auto_submitted', 'Auto Submitted'),
    ]
    
    RESULT_CHOICES = [
        ('passed', 'Passed'),
        ('failed', 'Failed'),
        ('pending', 'Pending'),
    ]
    
    id = AutoField(primary_key=True)
    user = ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_attempts')
    quiz = ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    start_time = DateTimeField(auto_now_add=True)
    end_time = DateTimeField(null=True, blank=True)
    score = FloatField(null=True, blank=True, validators=[MinValueValidator(0), MaxValueValidator(100)])
    pass_fail = CharField(max_length=20, choices=RESULT_CHOICES, default='pending')
    attempt_status = CharField(max_length=20, choices=STATUS_CHOICES, default='in_progress')
    time_spent_seconds = IntegerField(default=0)
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.email} - {self.quiz.title}"
    
    @property
    def is_active(self):
        return self.attempt_status == 'in_progress'
    
    class Meta:
        db_table = 'quizattempt'
        ordering = ['-start_time']
        indexes = [
            Index(fields=['user', 'quiz']),
            Index(fields=['attempt_status']),
        ]
```

#### StudentAnswer Model

```python
class StudentAnswer(models.Model):
    id = AutoField(primary_key=True)
    attempt = ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name='answers')
    question = ForeignKey(Question, on_delete=models.CASCADE)
    answer_text = TextField(blank=True)
    is_correct = BooleanField(default=False)
    marks_earned = FloatField(default=0)
    answered_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.attempt}: Q{self.question.order}"
    
    class Meta:
        db_table = 'studentanswer'
        unique_together = ['attempt', 'question']
        indexes = [
            Index(fields=['attempt']),
            Index(fields=['question']),
        ]
```

#### ProctoringViolation Model

```python
class ProctoringViolation(models.Model):
    VIOLATION_TYPES = [
        ('tab_switch', 'Tab Switch'),
        ('window_blur', 'Window Blur'),
        ('dev_tools', 'Developer Tools'),
        ('right_click', 'Right Click'),
    ]
    
    id = AutoField(primary_key=True)
    attempt = ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name='violations')
    violation_type = CharField(max_length=20, choices=VIOLATION_TYPES)
    timestamp = DateTimeField(auto_now_add=True)
    ip_address = GenericIPAddressField()
    user_agent = TextField()
    details = TextField(null=True, blank=True)
    created_at = DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.attempt}: {self.violation_type}"
    
    class Meta:
        db_table = 'proctoringviolation'
        ordering = ['-timestamp']
        indexes = [
            Index(fields=['attempt']),
            Index(fields=['violation_type']),
        ]
```

### 5.3 Key Constraints and Relationships

| Constraint | Details |
|-----------|---------|
| **Uniqueness** | user-quiz-attempt: One active attempt per student per quiz |
| **Referential Integrity** | All ForeignKeys with CASCADE delete for data consistency |
| **Primary Keys** | Auto-increment for all tables |
| **Check Constraints** | passing_score: 0-100, duration_minutes: >0, marks: >0 |
| **Not Null** | Critical fields enforced (title, question_text, option_text) |
| **Indexes** | Foreign keys indexed for query performance |
| **Unique Indexes** | roll_no (nullable), user in UserProfile |

---

## 6. API & URL Routes

### 6.1 Authentication Routes

```
GET/POST  /login/
    Purpose: User login
    Parameters:
        - email or username (string)
        - password (string)
    Response: 
        - Success: Redirect to role-based dashboard
        - Failure: Display error message

GET/POST  /register/
    Purpose: New user registration
    Parameters:
        - email (string, unique)
        - password (string, min 8 chars)
        - confirm_password (string)
        - role (enum: student, teacher)
        - department (string)
        - roll_no (string, optional)
    Response:
        - Success: Create UserProfile, redirect to login
        - Failure: Display validation errors

GET  /logout/
    Purpose: User logout
    Response:
        - Clear session
        - Redirect to login page

GET  /dashboard/
    Purpose: Redirect to role-based dashboard
    Response:
        - Student: /attempt/student/
        - Teacher: /quiz/teacher/
        - Admin: /quiz/admin/
```

### 6.2 Student Routes

```
GET  /attempt/student/
    Purpose: Student dashboard
    Response:
        - Statistics (total attempts, avg score, available quizzes, passed quizzes)
        - Pending quizzes list
        - In-progress quizzes
        - Completed quizzes with scores

GET/POST  /attempt/start/<quiz_id>/
    Purpose: Start new quiz attempt
    Parameters:
        - quiz_id (integer)
    Response:
        - Create QuizAttempt record
        - Redirect to /attempt/<attempt_id>/

GET  /attempt/<attempt_id>/
    Purpose: Quiz attempt interface
    Parameters:
        - attempt_id (integer)
        - question_index (optional, integer)
    Response:
        - Render quiz page with current question
        - Load proctoring scripts
        - Display timer, navigation grid

POST  /attempt/<attempt_id>/save-answer/
    Purpose: Auto-save or manual save answer (AJAX)
    Parameters (JSON):
        - question_id (integer)
        - answer_text (string)
    Response (JSON):
        - {"status": "success", "message": "Answer saved"}
        - {"status": "error", "message": "Save failed"}

POST  /attempt/<attempt_id>/submit/
    Purpose: Submit quiz attempt (AJAX)
    Parameters (JSON):
        - confirm (boolean)
    Response (JSON):
        - Calculate score
        - Set pass_fail status
        - Return results_url

GET  /attempt/<attempt_id>/results/
    Purpose: Display quiz results
    Parameters:
        - attempt_id (integer)
    Response:
        - Score (numerical, percentage)
        - Pass/fail status
        - Time spent
        - Violation summary
        - Question review (if allowed)

GET  /attempt/history/
    Purpose: View attempt history
    Response:
        - List of all student attempts with scores and dates
```

### 6.3 Teacher Routes

```
GET  /quiz/teacher/
    Purpose: Teacher dashboard
    Response:
        - Statistics (total quizzes, published, attempts, avg performance)
        - Quiz management table
        - "Create New Quiz" button

GET/POST  /quiz/create/
    Purpose: Create new quiz
    Parameters:
        - title (string)
        - description (string, optional)
        - duration_minutes (integer)
        - passing_score (integer, 0-100)
        - shuffle_questions (boolean)
        - allow_review (boolean)
    Response:
        - Create Quiz record with status="draft"
        - Redirect to quiz editor

GET/POST  /quiz/<quiz_id>/edit/
    Purpose: Edit quiz metadata
    Parameters:
        - title (string)
        - description (string)
        - duration_minutes (integer)
        - passing_score (integer)
        - shuffle_questions (boolean)
        - allow_review (boolean)
    Response:
        - Update quiz record
        - Reload editor page

POST  /quiz/<quiz_id>/add-question/
    Purpose: Add question to quiz (AJAX)
    Parameters (JSON):
        - question_text (string)
        - question_type (enum: mcq, true_false, short_answer)
        - marks (integer)
        - options (array of objects for MCQ/True-False)
        - image (file, optional)
    Response (JSON):
        - {"status": "success", "question": {question_data}}
        - {"status": "error", "message": "Validation error"}

POST  /quiz/<quiz_id>/edit-question/<question_id>/
    Purpose: Edit existing question (AJAX)
    Parameters (JSON): Same as add-question
    Response (JSON): Updated question data

POST  /quiz/<quiz_id>/delete-question/<question_id>/
    Purpose: Delete question from quiz (AJAX)
    Response (JSON):
        - {"status": "success", "message": "Question deleted"}

POST  /quiz/<quiz_id>/publish/
    Purpose: Publish quiz
    Parameters (JSON):
        - confirm (boolean)
    Validation:
        - At least 1 question
        - Required fields filled
        - Duration > 0
        - Passing score ≤ 100
    Response:
        - Set quiz.is_published = true
        - Set published_at timestamp
        - Return success message

GET  /quiz/<quiz_id>/delete/
    Purpose: Delete quiz (soft delete)
    Response:
        - Confirmation modal
        - Mark quiz as deleted (cascade to attempts)

GET  /quiz/<quiz_id>/results/
    Purpose: View quiz analytics
    Parameters:
        - quiz_id (integer)
    Response:
        - Total attempts, pass rate, average score
        - Highest/lowest scores
        - Question-wise analysis
        - Link to individual student attempts

GET  /quiz/<quiz_id>/results/<attempt_id>/
    Purpose: View individual student attempt
    Response:
        - Student name
        - Submission timestamp
        - Time spent
        - Final score
        - All questions with student answers and correct answers
```

### 6.4 Admin Routes

```
GET  /quiz/admin/
    Purpose: Admin dashboard
    Response:
        - Total users, students, teachers count
        - Total quizzes, attempts
        - System health status
        - Top performers
        - Recent violations

GET  /admin/users/
    Purpose: User management
    Response:
        - Table of all users with filters
        - Role, department, status columns
        - Actions (View, Edit, Deactivate)

POST  /admin/user/<user_id>/deactivate/
    Purpose: Deactivate user account
    Response:
        - Set is_active = false
        - Return success message

POST  /admin/user/<user_id>/reactivate/
    Purpose: Reactivate user account
    Response:
        - Set is_active = true

POST  /admin/user/<user_id>/reset-password/
    Purpose: Reset user password
    Parameters (JSON):
        - new_password (string)
    Response:
        - Update password hash
        - Return success message

GET  /admin/violations/
    Purpose: View proctoring violations
    Parameters:
        - date_from (optional, date)
        - date_to (optional, date)
        - violation_type (optional, enum)
    Response:
        - List of violations with timestamps
        - Attempt and student details
        - IP addresses
```

### 6.5 Proctoring Routes

```
POST  /proctoring/log-violation/
    Purpose: Log proctoring violation (AJAX)
    Parameters (JSON):
        - attempt_id (integer)
        - violation_type (enum: tab_switch, window_blur, dev_tools, right_click)
        - details (string, optional)
    Response (JSON):
        - {"status": "success", "violation_count": 2}
        - If violation_count ≥ 3: {"auto_submit": true, "redirect_url": "/results/"}

GET  /proctoring/logs/<attempt_id>/
    Purpose: Get violation logs for attempt (AJAX)
    Response (JSON):
        - Array of violations with timestamps
        - Total violation count
```

---

## 7. User Workflows

### 7.1 Student Quiz Attempt Workflow

**Step-by-Step Process:**

1. **Dashboard Access**
   - Student logs in with email/password
   - System authenticates and creates session
   - Redirect to student dashboard at `/attempt/student/`
   - Display quiz statistics and available quizzes

2. **Quiz Selection**
   - Student views "Pending Quizzes" section
   - Clicks "Start Quiz" button for desired quiz
   - System validates quiz is published and accessible
   - Initiates POST to `/attempt/start/<quiz_id>/`

3. **Attempt Initialization**
   - System creates QuizAttempt record:
     - user_id = logged-in student
     - quiz_id = selected quiz
     - start_time = current datetime
     - attempt_status = "in_progress"
   - Retrieve quiz questions from database
   - If shuffle_questions = true, randomize question order
   - Redirect to `/attempt/<attempt_id>/`

4. **Quiz Page Load**
   - Render quiz attempt template
   - Load first question (index 0)
   - Display question navigation grid
   - Start countdown timer (quiz.duration_minutes × 60 seconds)
   - Initialize proctoring monitors:
     - Monitor document.hidden (tab switch)
     - Monitor window blur event
     - Prevent developer tools
     - Disable right-click

5. **Question Navigation**
   - Student views current question with:
     - Question number and type
     - Question text
     - Question image (if available)
     - Marks allocated
     - Answer options or input field

6. **Answer Input**
   - MCQ: Student selects one radio button option
   - True/False: Student selects True or False
   - Short Answer: Student types response in text area

7. **Auto-Save Mechanism**
   - Every 10 seconds: Check if answer changed
   - If changed, trigger AJAX POST to `/attempt/<attempt_id>/save-answer/`
   - Send: attempt_id, question_id, answer_text
   - Display "Saving..." indicator
   - Update UI to show "Saved" status
   - Continue without interrupting student

8. **Question Navigation**
   - Student clicks Previous/Next buttons or navigation grid number
   - Trigger manual save of current answer
   - Load selected question
   - Update navigation grid to show visited status

9. **Timer Monitoring**
   - Timer updates every 1 second
   - Color changes:
     - Green: >5 minutes remaining
     - Yellow: 2-5 minutes remaining
     - Red: <2 minutes remaining
   - Warning notification at <1 minute
   - Display warning banner at 30 seconds

10. **Proctoring Event Handling**
    - **Tab Switch Detected:**
      - Monitor document.hidden property
      - Display warning banner
      - Log violation: type="tab_switch", timestamp=now, ip_address, user_agent
      - Increment violation count badge
      
    - **Window Blur Detected:**
      - Monitor window blur event
      - Display warning modal
      - Log violation: type="window_blur"
      - Increment violation count
      
    - **Developer Tools Attempt:**
      - Prevent F12, Ctrl+Shift+I, Ctrl+Shift+C, Ctrl+Shift+J
      - Disable right-click
      - Log violation: type="dev_tools" or "right_click"
      - Display message: "Developer tools not allowed"
      
    - **Violation Count ≥ 3:**
      - Auto-submit quiz immediately
      - Set attempt_status = "auto_submitted"
      - Proceed to score calculation
      - Redirect to results page with message

11. **Quiz Submission**
    - Student clicks "Submit" button (visible on last question)
    - Display confirmation modal
    - If confirmed:
      - POST to `/attempt/<attempt_id>/submit/`
      - Stop timer
      - Lock all inputs (prevent further edits)
      - Calculate final score:
        - For MCQ/True-False: Count exact matches
        - Score = (Correct Answers / Total Questions) × 100
      - Determine pass/fail:
        - If score ≥ quiz.passing_score: pass_fail = "passed"
        - Else: pass_fail = "failed"
      - Set attempt_status = "submitted"
      - Set end_time = current datetime
      - Calculate time_spent_seconds = (end_time - start_time).total_seconds()
      - Save all records to database

12. **Time Expiry**
    - If timer reaches 0:
      - Auto-submit quiz automatically
      - Same process as manual submit (step 11)
      - Set attempt_status = "auto_submitted"
      - Display message: "Time expired. Quiz auto-submitted."

13. **Results Display**
    - Redirect to `/attempt/<attempt_id>/results/`
    - Display results page with:
      - Large score display (e.g., "85/100" and "85%")
      - Pass/Fail status badge (green "PASSED" or red "FAILED")
      - Time spent (e.g., "15 minutes 30 seconds")
      - Submission timestamp
      - Violation summary:
        - Total violations count
        - List of violations with timestamps and types
      - Question review section (if quiz.allow_review = true):
        - For each question:
          - Question text
          - Student's answer
          - Correct answer
          - Marks earned
          - Explanation (if provided by teacher)
      - "Back to Dashboard" button

14. **Attempt History**
    - Student can view all past attempts at `/attempt/history/`
    - Display table with:
      - Quiz title
      - Score and pass/fail status
      - Submission date
      - Link to view results
    - Can re-view any completed attempt

---

### 7.2 Teacher Quiz Creation Workflow

**Step-by-Step Process:**

1. **Dashboard Access**
   - Teacher logs in
   - Redirect to teacher dashboard at `/quiz/teacher/`
   - Display statistics and quiz management table

2. **Quiz Creation Initiation**
   - Click "Create New Quiz" button
   - Redirect to `/quiz/create/`

3. **Quiz Metadata Input**
   - Fill quiz builder form with:
     - **Title** (required): "Mathematics Chapter 3 Quiz"
     - **Description** (optional): "Test your knowledge of trigonometry"
     - **Duration** (required, minutes): 45
     - **Passing Score** (required, 0-100): 60
     - **Shuffle Questions** (toggle): OFF (default)
     - **Allow Review** (toggle): ON (default)
   - Click "Save Quiz"
   - System creates Quiz record:
     - status = "draft"
     - created_by = current teacher
     - is_published = false
   - Redirect to quiz editor

4. **Question Addition**
   - Click "Add Question" button
   - Modal dialog opens with fields:
     - Question Text (required)
     - Question Type dropdown (MCQ / True-False / Short Answer)
     - Marks (required, >0)
     - Image Upload (optional)
     - Save button

5. **Question Type Selection**

   **For MCQ Questions:**
   - Select "MCQ" from dropdown
   - Options section appears with:
     - Multiple option fields (add more button)
     - Each option has: Text field + Radio button for "Correct"
     - Minimum 2 options required
   - Fill options, mark correct answer
   - Click "Save Question"
   - System creates Question record with:
     - question_type = "mcq"
     - order = auto-increment
     - Creates QuestionOption records for each option
   - Display saved question in quiz

   **For True/False Questions:**
   - Select "True/False" from dropdown
   - Options auto-generate: True | False
   - Select which is correct
   - Click "Save Question"
   - System creates Question with two auto-generated options

   **For Short Answer Questions:**
   - Select "Short Answer" from dropdown
   - Additional field: "Sample Answer" (teacher provides reference)
   - Field: "Marking Criteria" (instructions for manual grading)
   - Click "Save Question"
   - Note: No auto-grading; teacher reviews answers later

6. **Question Management**
   - View list of added questions with:
     - Question number
     - Question text preview
     - Type indicator
     - Marks
     - Edit button
     - Delete button
   - Reorder questions via drag-drop or order field
   - Edit question: Click edit icon → Modal pre-filled with data → Save changes
   - Delete question: Click delete icon → Confirmation → Remove from quiz

7. **Quiz Validation**
   - Before publishing, system validates:
     - At least 1 question ✓
     - Title filled ✓
     - Duration > 0 ✓
     - Passing score between 0-100 ✓
     - All questions have options ✓
     - All questions have correct answer marked ✓

8. **Quiz Publishing**
   - Click "Publish" button
   - System checks validation (step 7)
   - If passes: Display confirmation modal
   - On confirmation:
     - Set is_published = true
     - Set published_at = current datetime
     - Save to database
   - Display success message
   - Quiz now visible to students

9. **Quiz Management**
   - Teacher can:
     - Edit quiz metadata (while draft or after publication)
     - Add/remove questions (while draft; limited after publication)
     - Unpublish quiz (revert to draft)
     - Delete quiz (with confirmation) - cascades to all attempts

10. **Quiz Analytics**
    - Click "View Results" button
    - Redirect to `/quiz/<quiz_id>/results/`
    - Display overview statistics:
      - Total attempts by students
      - Pass rate (percentage)
      - Average score (percentage)
      - Highest score
      - Lowest score
      - Median score
    - Question-wise breakdown:
      - For each question:
        - % of students who answered correctly
        - Most commonly selected option (for MCQ)
        - Difficulty indicator (easy/medium/hard based on % correct)
    - Student list table with:
      - Student name
      - Score
      - Pass/Fail status
      - Time spent
      - Submission date
      - Link to detailed view

11. **Individual Attempt Review**
    - Click on student name from results table
    - View detailed attempt at `/quiz/<quiz_id>/results/<attempt_id>/`
    - Display:
      - Student name and details
      - Submission timestamp
      - Total time spent
      - Final score and pass/fail status
      - For each question:
        - Question text and type
        - Student's answer
        - Correct answer
        - Marks awarded
        - (For short answer) Checkbox to mark as correct/incorrect for manual grading
    - Save manual grading for short answer questions

---

### 7.3 Admin Management Workflow

**Step-by-Step Process:**

1. **Admin Dashboard Access**
   - Admin logs in
   - Redirect to `/quiz/admin/`
   - Display system overview:
     - Total users count
     - Active students count
     - Active teachers count
     - Total quizzes count
     - Total quiz attempts count
     - System health status (green/yellow/red)

2. **User Management**
   - Admin navigates to `/admin/users/`
   - View user management table:
     - Columns: Username, Email, Role, Department, Status
     - Rows: Each user with action buttons
   
3. **User Filtering**
   - Click filter options:
     - By Role: Student / Teacher / Admin dropdown
     - By Department: List of departments
     - By Status: Active / Inactive toggle
   - Apply filters
   - Table updates dynamically

4. **View User Profile**
   - Click on username or "View" button
   - Display user profile page:
     - Name, email, role, department
     - Roll number (if student)
     - Account creation date
     - Last login timestamp
     - Activity statistics (quizzes attempted, results, etc.)
     - Action buttons: Edit, Deactivate/Reactivate, Reset Password

5. **Edit User**
   - Click "Edit" button
   - Open user edit form with fields:
     - Email (may be read-only)
     - First/Last Name
     - Department
     - Roll Number (for students)
     - Role (may be read-only for data integrity)
   - Save changes
   - Update user record

6. **Deactivate User**
   - Click "Deactivate" button
   - Confirmation modal
   - On confirmation:
     - Set user.is_active = false
     - User cannot log in
     - User's data retained for audit
     - Display success message

7. **Reactivate User**
   - Click "Reactivate" button for inactive user
   - On confirmation:
     - Set user.is_active = true
     - User can log in again

8. **Reset Password**
   - Click "Reset Password" button
   - Modal dialog with:
     - Option 1: Generate temporary password
     - Option 2: Send password reset email
     - Display new password or confirmation
   - User must change password on next login

9. **Proctoring Violation Monitoring**
   - Navigate to `/admin/violations/`
   - View violation logs with:
     - Violation type (tab_switch, window_blur, dev_tools, right_click)
     - Timestamp
     - Student name
     - Quiz title
     - IP address
     - User agent

10. **Violation Filtering**
    - Filter by:
      - Date range (from date, to date)
      - Violation type (checkboxes for each type)
      - Student name (search)
      - Quiz title (search)
    - Export violation logs (CSV/Excel)

11. **Platform Analytics**
    - Navigate to Analytics section
    - View charts and graphs:
      - Quiz attempts over time (line chart)
      - Pass rate trends (line chart)
      - Distribution of scores (histogram)
      - Top performing students (bar chart)
      - Most attempted quizzes (bar chart)
    - Export analytics reports

12. **System Monitoring**
    - View system health indicators:
      - Database status (online/offline)
      - Server uptime
      - Active sessions count
      - API response time (average)
      - Database backup status
      - Disk space usage
    - Alerts:
      - Database errors (if any)
      - High concurrent users warning
      - Backup failure notification
    - Action buttons: Restart services, Trigger backup

---

## 8. Security & Proctoring

### 8.1 Security Measures

**Authentication & Authorization:**

- **Registration Security:**
  - Email uniqueness validation
  - Password strength requirements (min 8 chars, mixed case recommended)
  - Password hashing using Django's default PBKDF2 hasher (100,000+ iterations)
  - Role-based profile creation

- **Login Security:**
  - Session-based authentication (Django sessions)
  - Password comparison using Django's check_password() with timing attack protection
  - Failed login attempt logging (for audit trails)
  - Session timeout after 30 minutes of inactivity
  - Secure session cookies with HttpOnly and Secure flags

- **Authorization:**
  - Role-based access control (Student, Teacher, Admin)
  - Decorator-based view protection:
    - @login_required: Redirect unauthenticated users
    - @user_passes_test: Verify role before view access
  - Model-level checks in views:
    - Students can only view their own attempts
    - Teachers can only manage their own quizzes
    - Admins have full system access

**CSRF Protection:**

- Django CSRF token on all forms
- CSRF middleware enabled
- Cookie-based token validation
- Token refresh for each form

**Data Protection:**

- **Password Hashing:**
  - PBKDF2 with SHA-256
  - 100,000+ iterations
  - Random salt per password
  - No plaintext passwords stored

- **Session Security:**
  - Secure session storage
  - Session ID randomization
  - HttpOnly cookies (JavaScript cannot access)
  - Secure flag (HTTPS only)
  - SameSite=Strict cookie policy

- **Input Validation:**
  - Form validation on client and server
  - Django ORM parameterized queries (SQL injection prevention)
  - Template auto-escaping (XSS prevention)
  - File upload validation (type, size)
  - URL parameter validation

- **Output Encoding:**
  - Django templates auto-escape all variables
  - Context objects with mark_safe() only when necessary
  - JSON responses properly formatted

**HTTPS & Transport Security:**

- HTTPS mandatory in production
- TLS 1.2 minimum
- Strong cipher suites
- HSTS headers configured
- Secure cookie transmission

**Database Security:**

- Parameterized queries via Django ORM
- No dynamic SQL construction
- Least privilege database user (limited permissions)
- Database backups encrypted
- Regular security patches

### 8.2 Proctoring System Architecture

**Proctoring Overview:**

The proctoring system uses client-side JavaScript monitoring combined with server-side logging to detect academic dishonesty.

**Detection Mechanisms:**

1. **Tab Switch Detection**
   ```javascript
   document.addEventListener('visibilitychange', function() {
       if (document.hidden) {
           // Student switched to another tab
           logViolation('tab_switch');
           showWarningBanner('Please return to quiz');
       }
   });
   ```
   - Monitors document.hidden property
   - Logs violation immediately
   - Displays warning banner (non-intrusive)
   - Increments violation counter

2. **Window Blur Detection**
   ```javascript
   window.addEventListener('blur', function() {
       // Student clicked outside browser
       logViolation('window_blur');
       showWarningModal('Quiz monitoring active');
   });
   ```
   - Monitors window blur event
   - Shows modal warning
   - Requires student acknowledgment to continue
   - Records timestamp and IP address

3. **Developer Tools Prevention**
   ```javascript
   // Disable F12, Ctrl+Shift+I, etc.
   document.addEventListener('keydown', function(e) {
       if (e.keyCode === 123 || // F12
           (e.ctrlKey && e.shiftKey && e.keyCode === 73) || // Ctrl+Shift+I
           (e.ctrlKey && e.shiftKey && e.keyCode === 67) || // Ctrl+Shift+C
           (e.ctrlKey && e.shiftKey && e.keyCode === 74)) { // Ctrl+Shift+J
           e.preventDefault();
           logViolation('dev_tools');
           console.log('%cDeveloper tools not allowed', 'color: red; font-size: 20px');
       }
   });
   
   // Override console methods
   console.log = console.warn = console.error = function() { };
   ```
   - Prevent F12 key press
   - Prevent Ctrl+Shift+I (Inspect)
   - Prevent Ctrl+Shift+C (Element inspector)
   - Prevent Ctrl+Shift+J (Console)
   - Prevent right-click context menu
   - Log attempts as violations

4. **Right-Click Prevention**
   ```javascript
   document.addEventListener('contextmenu', function(e) {
       e.preventDefault();
       logViolation('right_click');
       showTooltip('Right-click disabled');
       return false;
   });
   ```

### 8.3 Violation Detection Mechanisms

**Violation Types:**

| Type | Detection | Response | Logging |
|------|-----------|----------|---------|
| tab_switch | document.hidden | Warning banner | Violation record |
| window_blur | blur event | Warning modal | Violation record |
| dev_tools | keydown prevention | Message display | Violation record |
| right_click | contextmenu prevention | Tooltip | Violation record |

**Violation Logging Process:**

1. **Client-Side Detection:**
   - JavaScript detects proctoring event
   - Prepare violation data:
     ```javascript
     {
         attempt_id: <current_attempt_id>,
         violation_type: <type>,
         timestamp: new Date().toISOString(),
         details: <additional_info>
     }
     ```

2. **Server Logging:**
   - AJAX POST to `/proctoring/log-violation/`
   - Server receives violation data
   - Create ProctoringViolation record:
     - attempt_id (ForeignKey)
     - violation_type (CharField)
     - timestamp (DateTimeField)
     - ip_address (GenericIPAddressField) - extracted from request
     - user_agent (TextField) - from request headers
     - details (TextField) - optional
   - Save to database
   - Query violation count for current attempt
   - Return response:
     ```json
     {
         "status": "success",
         "violation_count": 2,
         "auto_submit": false
     }
     ```

3. **Auto-Submission on 3rd Violation:**
   - When violation_count reaches 3:
     ```python
     violation_count = ProctoringViolation.objects.filter(
         attempt=attempt
     ).count()
     
     if violation_count >= 3:
         attempt.attempt_status = 'auto_submitted'
         calculate_score(attempt)
         attempt.save()
         return {
             "status": "auto_submitted",
             "redirect_url": f"/attempt/{attempt.id}/results/"
         }
     ```
   - JavaScript receives auto_submit flag
   - Redirect to results page
   - Display message: "Quiz auto-submitted due to proctoring violations"

4. **Violation Summary in Results:**
   - Results page template queries violations:
     ```python
     violations = attempt.violations.all().order_by('-timestamp')
     ```
   - Display:
     - Total violation count
     - Table of violations with timestamps
     - Violation types
     - Impact on score (if applicable)

### 8.4 Data Protection Measures

**At Rest:**
- Database encryption (native PostgreSQL encryption or application-level)
- Encrypted backups
- Secure file storage for uploaded images
- Access control to database files

**In Transit:**
- HTTPS/TLS 1.2+ for all connections
- Secure WebSocket (WSS) if real-time features added
- Certificate pinning (production)

**In Memory:**
- Avoid storing sensitive data in memory
- Encrypt session tokens
- Clear buffers after use
- Secure random number generation

**Logging & Audit:**
- Log all security events (login, logout, violations)
- No sensitive data in logs (passwords masked, tokens truncated)
- Centralized log storage
- Regular log reviews
- Retention: 1 year for violation logs, 2 years for audit logs

---

## 9. UI/UX Design Guidelines

### 9.1 Design System

**Color Palette:**

| Color | Hex | Usage |
|-------|-----|-------|
| Navy | #0a0f1e | Primary background, dark mode |
| Blue | #3b82f6 | Primary CTA, links |
| Purple | #7c3aed | Secondary CTA, accents |
| Green | #22c55e | Success, passed status |
| Red | #ef4444 | Error, failed status |
| Yellow | #eab308 | Warning, timer <5 min |
| Gray-200 | #e5e7eb | Light backgrounds |
| Gray-800 | #1f2937 | Text on light backgrounds |

**Typography:**

- **Headings:** Syne font family
  - H1: 48px, bold, line-height 1.2
  - H2: 36px, bold
  - H3: 24px, semi-bold
  - H4: 20px, semi-bold

- **Body:** Inter font family
  - Regular: 16px, line-height 1.5
  - Small: 14px
  - Extra small: 12px
  - Line height: 1.5 for readability

**Components:**

- **Buttons:**
  - Primary: Blue background, white text, rounded-lg
  - Secondary: Purple outline, purple text
  - Danger: Red background, white text
  - Disabled: Gray background, gray text, no hover
  - Hover: 10% darker shade
  - Focus: Outline with blue ring
  - Padding: 12px 24px (lg), 10px 20px (md), 8px 16px (sm)

- **Cards:**
  - Glassmorphism effect: Semi-transparent with backdrop blur
  - Border: 1px rgba(255,255,255,0.2)
  - Shadow: 0 8px 32px rgba(0,0,0,0.1)
  - Border-radius: 20px
  - Padding: 24px

- **Forms:**
  - Label: 14px, bold, above input
  - Input: 16px, padding 12px, border 1px gray, rounded-lg
  - Focus: Blue border, blue outline ring
  - Error: Red border, red error text below
  - Placeholder: Light gray, subtle

- **Navigation:**
  - Top navbar: 60px height, sticky positioning
  - Sidebar (teacher/admin): 250px width, collapse to mobile menu
  - Breadcrumbs: Gray text, > separator, current bold

### 9.2 Responsive Design Strategy

**Breakpoints:**

```css
Mobile:     < 640px   (phones)
Tablet:     640px - 1023px
Desktop:    1024px - 1279px
Large:      ≥ 1280px
```

**Mobile-First Approach:**

1. **Default (Mobile):**
   - Single column layout
   - Full-width content
   - Stacked navigation (hamburger menu)
   - Large touch targets (44px minimum)
   - Simplified navigation

2. **Tablet (640px+):**
   - Two-column layouts where appropriate
   - Horizontal navigation bar
   - Wider content with margins
   - Grid layouts (2 columns)

3. **Desktop (1024px+):**
   - Multi-column layouts
   - Sidebar navigation
   - Optimized spacing
   - Grid layouts (3-4 columns)

4. **Large Screens (1280px+):**
   - Maximum width containers (1280px)
   - Centered content
   - Enhanced spacing
   - Optimized typography sizes

**Responsive Images:**

```html
<img 
  src="image-small.jpg"
  srcset="image-small.jpg 640w, 
          image-medium.jpg 1024w, 
          image-large.jpg 1280w"
  alt="description"
/>
```

**Responsive Typography:**

```css
/* Mobile: 16px */
body { font-size: 16px; }

/* Tablet: 17px */
@media (min-width: 640px) {
  body { font-size: 17px; }
}

/* Desktop: 18px */
@media (min-width: 1024px) {
  body { font-size: 18px; }
}
```

### 9.3 Key Screen Layouts

**Login Page Layout:**

```
┌─────────────────────────────────┐
│                                 │
│         QuizTech Logo            │
│                                 │
│    ┌───────────────────────┐    │
│    │  Sign In              │    │
│    │                       │    │
│    │  Email/Username       │    │
│    │  [________________]   │    │
│    │                       │    │
│    │  Password             │    │
│    │  [________________]   │    │
│    │                       │    │
│    │  [ Sign In Button ]   │    │
│    │                       │    │
│    │  Don't have account?  │    │
│    │  Create one here      │    │
│    └───────────────────────┘    │
│                                 │
└─────────────────────────────────┘
```

**Student Dashboard (Desktop):**

```
┌─────────────────────────────────────────────────────┐
│ QuizTech  [Search]    Profile ▼  Logout             │
├─────────────────────────────────────────────────────┤
│                                                     │
│  Dashboard                                          │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐                │
│  │ Total        │  │ Average      │                │
│  │ Attempts: 5  │  │ Score: 78%   │                │
│  └──────────────┘  └──────────────┘                │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐                │
│  │ Available    │  │ Passed       │                │
│  │ Quizzes: 3   │  │ Quizzes: 4   │                │
│  └──────────────┘  └──────────────┘                │
│                                                     │
│  Pending Quizzes                                    │
│  ┌─────────────────┐  ┌─────────────────┐          │
│  │ Quiz 1          │  │ Quiz 2          │          │
│  │ 45 minutes      │  │ 30 minutes      │          │
│  │ [Start]         │  │ [Start]         │          │
│  └─────────────────┘  └─────────────────┘          │
│                                                     │
│  In-Progress Quizzes                                │
│  ┌─────────────────┐                               │
│  │ Quiz 5          │                               │
│  │ 12 min remain   │                               │
│  │ [Continue]      │                               │
│  └─────────────────┘                               │
│                                                     │
│  Completed Quizzes                                  │
│  ┌─────────────────┐  ┌─────────────────┐          │
│  │ Quiz 3: 92/100  │  │ Quiz 4: 65/100  │          │
│  │ ✓ PASSED        │  │ ✗ FAILED        │          │
│  │ [View Results]  │  │ [View Results]  │          │
│  └─────────────────┘  └─────────────────┘          │
│                                                     │
└─────────────────────────────────────────────────────┘
```

**Quiz Attempt Page (Desktop):**

```
┌──────────────────────────────────────────────────────────┐
│ QuizTech  Mathematics Ch3: 15 min 30 sec remaining      │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  Q1  Q2  Q3  Q4  Q5  Q6  Q7  Q8  Q9  Q10                │
│  [ ][ ][✓][ ][ ][ ][ ][ ][ ][ ]                         │
│                                                          │
│  ┌────────────────────────────┐  ┌─────────────────┐   │
│  │ Question 3 of 10           │  │ Violations: 1   │   │
│  │ Multiple Choice            │  │ ⚠ Warning       │   │
│  │ 2 marks                    │  └─────────────────┘   │
│  │                            │                        │
│  │ What is sin(30°)?          │                        │
│  │                            │                        │
│  │ ◉ 0.5                      │                        │
│  │ ○ 0.866                    │                        │
│  │ ○ 1                        │                        │
│  │ ○ √3/2                     │                        │
│  │                            │                        │
│  │  [Previous] [Next] [Submit]│                        │
│  └────────────────────────────┘                        │
│                                                        │
│  Saving...                                            │
└──────────────────────────────────────────────────────────┘
```

**Results Page:**

```
┌─────────────────────────────────────┐
│ QuizTech Results                    │
├─────────────────────────────────────┤
│                                     │
│          Score: 85/100              │
│                                     │
│        ✓ PASSED                     │
│                                     │
│  Time Spent: 28 minutes 45 seconds  │
│  Submitted: 2024-12-15 14:32 PM    │
│                                     │
│  Violations Summary                 │
│  • 1 tab switch (2:15 PM)          │
│  • Total: 1 violation               │
│                                     │
│  ┌─────────────────────────┐        │
│  │ Review Answers          │        │
│  │                         │        │
│  │ Question 1: CORRECT ✓   │        │
│  │ Question 2: CORRECT ✓   │        │
│  │ Question 3: INCORRECT ✗ │        │
│  │ ...                     │        │
│  └─────────────────────────┘        │
│                                     │
│      [Back to Dashboard]            │
│                                     │
└─────────────────────────────────────┘
```

---

## 10. Testing Strategy

### 10.1 Unit Testing

**Scope:**
- Model methods and properties
- View logic (non-template)
- Utility functions
- Scoring calculations
- Validation logic

**Example Test Cases:**

```python
# Test scoring calculation
def test_score_calculation():
    quiz = Quiz.objects.create(title="Test Quiz", duration_minutes=30)
    attempt = QuizAttempt.objects.create(user=student, quiz=quiz)
    
    # Create 4 questions
    for i in range(4):
        q = Question.objects.create(quiz=quiz, question_text=f"Q{i}", marks=1)
        QuestionOption.objects.create(question=q, option_text="A", is_correct=True)
    
    # 3 correct, 1 incorrect
    StudentAnswer.objects.create(attempt=attempt, question=Q1, is_correct=True)
    StudentAnswer.objects.create(attempt=attempt, question=Q2, is_correct=True)
    StudentAnswer.objects.create(attempt=attempt, question=Q3, is_correct=True)
    StudentAnswer.objects.create(attempt=attempt, question=Q4, is_correct=False)
    
    score = calculate_score(attempt)
    assert score == 75.0  # 3/4 = 0.75 = 75%

# Test pass/fail determination
def test_pass_fail_determination():
    quiz = Quiz.objects.create(title="Test", passing_score=70)
    attempt = QuizAttempt.objects.create(user=student, quiz=quiz, score=75)
    determine_pass_fail(attempt)
    assert attempt.pass_fail == 'passed'
    
    attempt.score = 65
    determine_pass_fail(attempt)
    assert attempt.pass_fail == 'failed'

# Test violation logging
def test_violation_logging():
    attempt = QuizAttempt.objects.create(user=student, quiz=quiz)
    log_violation(attempt, 'tab_switch', request)
    
    violations = ProctoringViolation.objects.filter(attempt=attempt)
    assert violations.count() == 1
    assert violations[0].violation_type == 'tab_switch'
```

**Target Coverage:**
- Models: 100%
- Views: 80%+
- Utilities: 95%+

### 10.2 Integration Testing

**Scope:**
- API endpoint workflows
- Database transactions
- Authentication flows
- End-to-end quiz process

**Test Scenarios:**

1. **User Registration and Login:**
   ```python
   def test_student_registration_and_login():
       # Register new student
       response = client.post('/register/', {
           'email': 'student@test.com',
           'password': 'SecurePass123',
           'role': 'student',
           'department': 'CS'
       })
       assert response.status_code == 302  # Redirect to login
       
       # Verify profile created
       profile = UserProfile.objects.get(user__email='student@test.com')
       assert profile.role == 'student'
       
       # Login
       response = client.post('/login/', {
           'email': 'student@test.com',
           'password': 'SecurePass123'
       })
       assert response.status_code == 302
       assert response.url == '/attempt/student/'
   ```

2. **Quiz Attempt Flow:**
   ```python
   def test_complete_quiz_workflow():
       # Start quiz
       response = client.get(f'/attempt/start/{quiz.id}/')
       assert response.status_code == 302
       
       attempt = QuizAttempt.objects.latest('id')
       assert attempt.attempt_status == 'in_progress'
       
       # Save answer
       response = client.post(f'/attempt/{attempt.id}/save-answer/', {
           'question_id': question.id,
           'answer_text': '0.5'
       }, content_type='application/json')
       assert response.json()['status'] == 'success'
       
       # Submit quiz
       response = client.post(f'/attempt/{attempt.id}/submit/', {
           'confirm': True
       }, content_type='application/json')
       assert response.json()['status'] == 'success'
       
       # Verify results
       attempt.refresh_from_db()
       assert attempt.attempt_status == 'submitted'
       assert attempt.score is not None
   ```

3. **Proctoring Violation Logging:**
   ```python
   def test_violation_logging_and_auto_submit():
       # Log 3 violations
       for i in range(3):
           response = client.post(f'/proctoring/log-violation/', {
               'attempt_id': attempt.id,
               'violation_type': 'tab_switch'
           }, content_type='application/json')
       
       # On 3rd violation, should auto-submit
       data = response.json()
       assert data['auto_submit'] == True
       
       attempt.refresh_from_db()
       assert attempt.attempt_status == 'auto_submitted'
   ```

### 10.3 User Acceptance Testing

**Student Workflows:**
- [ ] Register with valid/invalid credentials
- [ ] Login and view dashboard
- [ ] Start quiz and answer questions
- [ ] Auto-save functionality
- [ ] Navigate questions
- [ ] Submit quiz with confirmation
- [ ] View results with violation summary
- [ ] Review answers (if allowed)
- [ ] View attempt history

**Teacher Workflows:**
- [ ] Create new quiz with metadata
- [ ] Add MCQ questions with options
- [ ] Add True/False questions
- [ ] Add Short Answer questions
- [ ] Upload question images
- [ ] Edit/delete questions
- [ ] Reorder questions
- [ ] Publish quiz
- [ ] View analytics and results
- [ ] Review individual student attempts

**Admin Workflows:**
- [ ] View system dashboard
- [ ] Filter and manage users
- [ ] Deactivate/reactivate users
- [ ] Reset user passwords
- [ ] View violation logs
- [ ] Filter violations by type/date
- [ ] Export reports

**Acceptance Criteria:**
- All primary user flows work without errors
- Scoring calculations are accurate
- Violations detected and logged correctly
- Auto-submit works after 3 violations
- Database integrity maintained
- UI responsive on all devices
- No security vulnerabilities
- Page load times < 2 seconds

---

## 11. Deployment & Operations

### 11.1 Deployment Architecture

**Production Stack:**

```
Internet
   │
   ▼
Nginx (Reverse Proxy, Load Balancer)
   │
   ├──▶ Gunicorn (Worker 1)
   ├──▶ Gunicorn (Worker 2)
   └──▶ Gunicorn (Worker N)
   │
   ▼
PostgreSQL Database
   │
   └──▶ Replication (optional)
   
Static Files:
├──▶ Nginx (or CDN)
└──▶ Tailwind CSS (CDN)
```

**Environment Setup:**

1. **Server Requirements:**
   - OS: Ubuntu 20.04 LTS or higher
   - CPU: 2 cores minimum (4+ for production)
   - RAM: 4GB minimum (8GB+ for production)
   - Storage: SSD 20GB minimum
   - Network: Static IP, open ports 80 (HTTP) and 443 (HTTPS)

2. **Python Environment:**
   ```bash
   # Create virtual environment
   python3 -m venv /opt/quiztech/venv
   source /opt/quiztech/venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Database Setup:**
   ```sql
   -- Create PostgreSQL database
   CREATE DATABASE quiztech_db;
   CREATE USER quiztech_user WITH PASSWORD 'secure_password';
   ALTER ROLE quiztech_user SET client_encoding TO 'utf8';
   ALTER ROLE quiztech_user SET default_transaction_isolation TO 'read committed';
   ALTER ROLE quiztech_user SET default_transaction_deferrable TO on;
   GRANT ALL PRIVILEGES ON DATABASE quiztech_db TO quiztech_user;
   ```

4. **Django Configuration:**
   ```python
   # settings.py (production)
   DEBUG = False
   ALLOWED_HOSTS = ['quiztech.com', 'www.quiztech.com']
   SECRET_KEY = os.environ['SECRET_KEY']
   
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'quiztech_db',
           'USER': 'quiztech_user',
           'PASSWORD': os.environ['DB_PASSWORD'],
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   
   SECURE_SSL_REDIRECT = True
   SESSION_COOKIE_SECURE = True
   CSRF_COOKIE_SECURE = True
   SECURE_BROWSER_XSS_FILTER = True
   SECURE_CONTENT_SECURITY_POLICY = {...}
   ```

5. **Gunicorn Configuration:**
   ```bash
   # gunicorn_config.py
   bind = "127.0.0.1:8000"
   workers = 4
   worker_class = "sync"
   worker_connections = 1000
   timeout = 30
   accesslog = "/var/log/gunicorn/access.log"
   errorlog = "/var/log/gunicorn/error.log"
   ```

6. **Nginx Configuration:**
   ```nginx
   upstream gunicorn {
       server 127.0.0.1:8000;
   }
   
   server {
       listen 80;
       server_name quiztech.com www.quiztech.com;
       return 301 https://$server_name$request_uri;
   }
   
   server {
       listen 443 ssl http2;
       server_name quiztech.com www.quiztech.com;
       
       ssl_certificate /etc/letsencrypt/live/quiztech.com/fullchain.pem;
       ssl_certificate_key /etc/letsencrypt/live/quiztech.com/privkey.pem;
       
       client_max_body_size 5M;
       
       location /static/ {
           alias /opt/quiztech/static/;
       }
       
       location /media/ {
           alias /opt/quiztech/media/;
       }
       
       location / {
           proxy_pass http://gunicorn;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;
       }
   }
   ```

### 11.2 Environment Configuration

**Development Environment:**

```python
DEBUG = True
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': 'db.sqlite3',
    }
}
ALLOWED_HOSTS = ['localhost', '127.0.0.1']
SECURE_SSL_REDIRECT = False
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False
```

**Production Environment:**

```python
DEBUG = False
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ['DB_NAME'],
        'USER': os.environ['DB_USER'],
        'PASSWORD': os.environ['DB_PASSWORD'],
        'HOST': os.environ['DB_HOST'],
        'PORT': os.environ['DB_PORT'],
        'CONN_MAX_AGE': 600,
    }
}
ALLOWED_HOSTS = os.environ['ALLOWED_HOSTS'].split(',')
SECURE_SSL_REDIRECT = True
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```

**Environment Variables (.env):**

```bash
# Django
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=quiztech.com,www.quiztech.com

# Database
DB_ENGINE=django.db.backends.postgresql
DB_NAME=quiztech_db
DB_USER=quiztech_user
DB_PASSWORD=secure_database_password
DB_HOST=localhost
DB_PORT=5432

# Email (for notifications)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# Security
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True

# AWS (for backups - optional)
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_STORAGE_BUCKET_NAME=quiztech-backups
```

### 11.3 Backup and Recovery Strategy

**Backup Schedule:**

| Type | Frequency | Retention |
|------|-----------|-----------|
| Database Full | Daily (2 AM) | 30 days |
| Database Incremental | Every 6 hours | 7 days |
| User Files | Daily | 7 days |
| Configuration | Weekly | 90 days |

**Backup Process:**

```bash
#!/bin/bash
# daily_backup.sh

BACKUP_DIR="/var/backups/quiztech"
DB_NAME="quiztech_db"
DB_USER="quiztech_user"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Create backup directory
mkdir -p $BACKUP_DIR

# Backup PostgreSQL database
pg_dump -U $DB_USER $DB_NAME | gzip > $BACKUP_DIR/db_${TIMESTAMP}.sql.gz

# Backup uploaded files
tar -czf $BACKUP_DIR/media_${TIMESTAMP}.tar.gz /opt/quiztech/media/

# Upload to S3 (optional)
aws s3 cp $BACKUP_DIR/ s3://quiztech-backups/ --recursive

# Cleanup old backups (keep 30 days)
find $BACKUP_DIR -name "*.sql.gz" -mtime +30 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +30 -delete

# Log backup
echo "Backup completed: $TIMESTAMP" >> /var/log/quiztech/backup.log
```

**Recovery Process:**

```bash
#!/bin/bash
# recovery.sh

BACKUP_FILE=$1
DB_NAME="quiztech_db"
DB_USER="quiztech_user"

# Stop application
systemctl stop gunicorn

# Recreate database
psql -U postgres -c "DROP DATABASE IF EXISTS $DB_NAME;"
psql -U postgres -c "CREATE DATABASE $DB_NAME OWNER $DB_USER;"

# Restore database
zcat $BACKUP_FILE | psql -U $DB_USER $DB_NAME

# Restore media files (if needed)
# tar -xzf backup_media.tar.gz -C /opt/quiztech/

# Start application
systemctl start gunicorn

echo "Recovery completed from $BACKUP_FILE"
```

**Monitoring & Alerts:**

- Backup completion status (daily email)
- Database size monitoring
- Disk space alerts (>80% usage)
- Failed backup notifications
- Recovery test (monthly)

---

## 12. Appendices

### 12.1 Glossary of Terms

| Term | Definition |
|------|-----------|
| **Attempt** | Single instance of a student taking a quiz |
| **CSRF** | Cross-Site Request Forgery - security attack prevention |
| **Glassmorphism** | UI design using frosted glass effect |
| **MCQ** | Multiple Choice Question |
| **ORM** | Object-Relational Mapping - Django's database abstraction |
| **Proctoring** | Real-time monitoring to prevent exam cheating |
| **Violation** | Detected attempt at academic dishonesty |
| **XSS** | Cross-Site Scripting - injection attack type |
| **Session** | User connection to the application |
| **Widget** | Reusable UI component |
| **Middleware** | Software that processes requests/responses |
| **Context** | Data passed to template for rendering |

### 12.2 References and Documentation

**Django Official Documentation:**
- https://docs.djangoproject.com/

**Security Resources:**
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- Django Security: https://docs.djangoproject.com/en/stable/topics/security/
- NIST Cybersecurity Framework

**Accessibility Standards:**
- WCAG 2.1 Guidelines: https://www.w3.org/WAI/WCAG21/quickref/

**Frontend Frameworks:**
- Tailwind CSS: https://tailwindcss.com/
- Inter Font: https://fonts.google.com/specimen/Inter
- Syne Font: https://fonts.google.com/specimen/Syne

**Database:**
- PostgreSQL Documentation: https://www.postgresql.org/docs/
- SQLite Documentation: https://www.sqlite.org/docs.html

**Project Setup:**
- Gunicorn: https://gunicorn.org/
- Nginx: https://nginx.org/

### 12.3 Future Enhancement Possibilities

**Phase 2 Features:**

1. **AI-Powered Features**
   - Automatic short answer grading using NLP
   - Question difficulty prediction
   - Personalized learning recommendations
   - Smart question suggestions for teachers

2. **Advanced Proctoring**
   - Facial recognition (optional)
   - Audio monitoring
   - Screen recording
   - Mouse/keyboard activity tracking
   - Third-party tool integration (Honorlock, ProctorU)

3. **Gamification**
   - Points and badges system
   - Leaderboards
   - Achievement tracking
   - Streak counters

4. **Advanced Analytics**
   - Predictive analytics for student success
   - Learning path recommendations
   - Skill gap analysis
   - Performance trend charts

5. **Integrations**
   - LMS integration (Canvas, Blackboard, Moodle)
   - Third-party SSO (Google, Microsoft Azure)
   - SAML integration for enterprise
   - API for external tools

6. **Mobile Support**
   - Native mobile applications (iOS/Android)
   - Offline quiz capability
   - Push notifications

7. **Advanced Question Types**
   - Drag-and-drop matching
   - Code submission questions
   - Video submission
   - Mathematical expression evaluation
   - Image-based questions with clickable regions

8. **Collaboration Features**
   - Group quizzes
   - Peer review system
   - Discussion forums per quiz
   - Instructor notes for students

9. **Performance Optimization**
   - Caching layer (Redis)
   - Database query optimization
   - CDN for static assets
   - Service workers for offline support

10. **Enhanced Security**
    - Two-factor authentication (2FA)
    - Biometric authentication
    - End-to-end encryption
    - Rate limiting and DDoS protection

---

**Document Version:** 1.0  
**Last Updated:** May 16, 2026  
**Status:** Complete - Ready for Development

---

*This Software Requirements Specification document defines all functional and non-functional requirements for the QuizTech platform. It serves as the authoritative reference for development, testing, and deployment activities.*
