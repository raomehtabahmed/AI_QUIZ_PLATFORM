# 🎓 QuizTech - System Workflows & Diagrams

## System Workflow Diagrams

### 1. Student Quiz Attempt Flow

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                    STUDENT QUIZ ATTEMPT COMPLETE WORKFLOW                    │
└──────────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐
│   Student      │
│   Dashboard    │
└────────┬────────┘
         │ clicks "Start Quiz"
         ▼
┌─────────────────────────────────┐
│  Check Quiz Availability        │
│  ├─ Status == published?         │
│  ├─ Not already attempted?       │
│  └─ Quiz duration set?           │
└────────┬────────────────────────┘
         │ (✓ All checks pass)
         ▼
┌─────────────────────────────────┐
│  Create Attempt Record          │
│  ├─ attempt_id (auto)           │
│  ├─ user_id (from session)      │
│  ├─ quiz_id                     │
│  ├─ start_time = NOW()          │
│  └─ status = "in_progress"      │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  Load quiz_attempt.html Page    │
└────────┬────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────────┐
│         JAVASCRIPT INITIALIZATION             │
│  ┌──────────────────────────────────────┐    │
│  │  1. Timer Setup                      │    │
│  │     - duration_seconds = quiz.duration * 60 │
│  │     - start countdown                │    │
│  │     - update every 1 second          │    │
│  │     - color: green → yellow → red    │    │
│  └──────────────────────────────────────┘    │
│  ┌──────────────────────────────────────┐    │
│  │  2. Proctoring Monitor Activated     │    │
│  │     - Tab switch detection (active)  │    │
│  │     - Window blur detection (active) │    │
│  │     - Dev tools blocking (active)    │    │
│  │     - Right click prevention (active)│    │
│  └──────────────────────────────────────┘    │
│  ┌──────────────────────────────────────┐    │
│  │  3. Auto-Save Timer                  │    │
│  │     - save answer every 10 seconds   │    │
│  │     - if unsaved changes exist       │    │
│  └──────────────────────────────────────┘    │
└────────┬─────────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────────┐
│         QUIZ ATTEMPT IN PROGRESS              │
│  ┌──────────────────────────────────────┐    │
│  │  Question Display                    │    │
│  │  ├─ Current question                 │    │
│  │  ├─ Question text                    │    │
│  │  ├─ Marks (e.g., 5)                  │    │
│  │  └─ Options (radio buttons)          │    │
│  ├──────────────────────────────────────┤    │
│  │  Answer Selection                    │    │
│  │  ├─ User selects option              │    │
│  │  ├─ AJAX POST /attempt/save_answer/  │    │
│  │  ├─ Backend creates/updates Answer   │    │
│  │  └─ Response: { success: true }      │    │
│  ├──────────────────────────────────────┤    │
│  │  Question Navigation                 │    │
│  │  ├─ Question grid showing all Qs     │    │
│  │  ├─ Click to jump to question        │    │
│  │  ├─ Shows visited/unanswered state   │    │
│  │  └─ Auto-saves answer before jump    │    │
│  ├──────────────────────────────────────┤    │
│  │  Timer Display                       │    │
│  │  ├─ Shows remaining time             │    │
│  │  ├─ Color changes based on time left │    │
│  │  │  - > 5 min: Green                 │    │
│  │  │  - 2-5 min: Yellow                │    │
│  │  │  - < 2 min: Red                   │    │
│  │  ├─ Warning when < 1 minute          │    │
│  │  └─ Auto-submit when time = 0        │    │
│  └──────────────────────────────────────┘    │
│                                              │
│  ┌──────────────────────────────────────┐    │
│  │  PROCTORING MONITORING (Parallel)    │    │
│  │  ├─ Tab Switch Detection             │    │
│  │  │  └─ document.hidden property      │    │
│  │  │     + Violation banner displayed  │    │
│  │  │     + AJAX log violation          │    │
│  │  ├─ Window Blur Detection            │    │
│  │  │  └─ blur event on window          │    │
│  │  │     + Warning modal displayed     │    │
│  │  │     + AJAX log violation          │    │
│  │  ├─ Dev Tools Blocking               │    │
│  │  │  └─ F12, Ctrl+Shift+I blocked    │    │
│  │  │     + console.clear() override    │    │
│  │  │     + AJAX log violation          │    │
│  │  └─ Violation Counter                │    │
│  │     └─ Count ≥ 3? → Auto-submit      │    │
│  └──────────────────────────────────────┘    │
└────────┬─────────────────────────────────────┘
         │
         ▼ (Time expires OR Student submits)
┌─────────────────────────────────────────────────────┐
│  QUIZ SUBMISSION PROCESS                            │
│  ┌───────────────────────────────────────────────┐  │
│  │  1. Get all Answer records for this Attempt   │  │
│  │     Query: Answer.objects.filter(attempt=...)  │  │
│  └───────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────┐  │
│  │  2. For Each Question in Quiz:                │  │
│  │     ├─ Get student's Answer                   │  │
│  │     ├─ Get correct QuestionOption             │  │
│  │     ├─ Compare answers                        │  │
│  │     ├─ If match: correct_count += 1           │  │
│  │     └─ Accumulate marks earned                │  │
│  └───────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────┐  │
│  │  3. Calculate Score                           │  │
│  │     score = (correct_count / total_q) * 100   │  │
│  │     (e.g., 8/10 * 100 = 80%)                 │  │
│  └───────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────┐  │
│  │  4. Determine Pass/Fail                       │  │
│  │     if score >= quiz.passing_score:           │  │
│  │         status = "passed"                     │  │
│  │     else:                                     │  │
│  │         status = "failed"                     │  │
│  └───────────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────────┐  │
│  │  5. Update Attempt Record                     │  │
│  │     ├─ end_time = NOW()                       │  │
│  │     ├─ score = calculated_score               │  │
│  │     ├─ pass_fail = status                     │  │
│  │     ├─ time_spent = end_time - start_time     │  │
│  │     └─ attempt_status = "submitted"           │  │
│  └───────────────────────────────────────────────┘  │
└────────┬────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────┐
│  RESULTS PAGE DISPLAY                               │
│  ├─ Score (e.g., 80/100)                            │
│  ├─ Status Badge (PASSED / FAILED)                  │
│  ├─ Time Spent (e.g., 28 minutes)                   │
│  ├─ Violation Summary (e.g., 1 tab switch)          │
│  ├─ Question Review (if review allowed):            │
│  │  ├─ For each question:                           │
│  │  │  ├─ Your answer: [selected option]            │
│  │  │  ├─ Correct answer: [correct option]          │
│  │  │  ├─ Status: ✓ (correct) or ✗ (wrong)          │
│  │  │  └─ Marks: [earned] / [total]                 │
│  │  └─ Only if quiz.allow_review == True            │
│  └─ "Back to Dashboard" button                      │
└────────┬────────────────────────────────────────────┘
         │
         ▼
      [END]
```

### 2. Teacher Quiz Creation Flow

```
┌────────────────────────────────────────────────────────────────────────────┐
│              TEACHER QUIZ CREATION & PUBLISHING WORKFLOW                    │
└────────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐
│  Teacher       │
│  Dashboard     │
└────────┬────────┘
         │ clicks "Create New Quiz"
         ▼
┌──────────────────────────────────┐
│  Quiz Creation Form              │
│  ├─ Quiz Title (required)        │
│  ├─ Description (optional)       │
│  ├─ Duration (minutes, required) │
│  ├─ Passing Score % (required)   │
│  ├─ Shuffle Questions toggle     │
│  └─ Allow Review toggle          │
└────────┬─────────────────────────┘
         │ Teacher fills form & submits
         ▼
┌──────────────────────────────────────────────────┐
│  Backend: POST /quiz/create/                     │
│  ├─ Validate all required fields                │
│  ├─ Create Quiz record:                         │
│  │  ├─ title                                    │
│  │  ├─ description                              │
│  │  ├─ created_by = current_user                │
│  │  ├─ duration                                 │
│  │  ├─ passing_score                            │
│  │  ├─ shuffle_questions                        │
│  │  ├─ allow_review                             │
│  │  ├─ status = "draft" (not published yet)     │
│  │  └─ created_at = NOW()                       │
│  └─ Return {success: true, quiz_id: X}          │
└────────┬───────────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────────────┐
│  Quiz Builder Page Loads                         │
│  ├─ Quiz title displays                         │
│  ├─ "Add Question" button enabled                │
│  ├─ Questions list (empty initially)             │
│  ├─ Preview button (disabled until Q added)      │
│  └─ Publish button (disabled until Q added)      │
└────────┬───────────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────────────────────┐
│         QUESTION ADDITION LOOP (Repeat for Each Q)        │
│                                                          │
│  ┌────────────────────────────────────────────────┐     │
│  │  1. Teacher clicks "Add Question"              │     │
│  │     └─ Modal dialog opens                      │     │
│  └────────┬───────────────────────────────────────┘     │
│           │                                             │
│           ▼                                             │
│  ┌────────────────────────────────────────────────┐     │
│  │  2. Fill Question Details in Modal             │     │
│  │     ├─ Question text (required)                │     │
│  │     ├─ Question type selector:                 │     │
│  │     │  ├─ MCQ (Multiple Choice)                │     │
│  │     │  ├─ True/False                           │     │
│  │     │  └─ Short Answer                         │     │
│  │     ├─ Marks/Points (required)                 │     │
│  │     └─ Options (based on type):                │     │
│  │        │                                       │     │
│  │        ├─ MCQ:                                 │     │
│  │        │  ├─ Option A text field               │     │
│  │        │  ├─ Option B text field               │     │
│  │        │  ├─ Option C text field (optional)    │     │
│  │        │  ├─ Option D text field (optional)    │     │
│  │        │  └─ Radio buttons (select correct)    │     │
│  │        │                                       │     │
│  │        ├─ True/False:                          │     │
│  │        │  └─ Radio (True / False)              │     │
│  │        │                                       │     │
│  │        └─ Short Answer:                        │     │
│  │           └─ Sample answer text field          │     │
│  └────────┬───────────────────────────────────────┘     │
│           │ Teacher fills all fields                    │
│           ▼                                             │
│  ┌────────────────────────────────────────────────┐     │
│  │  3. Validate Question Form                     │     │
│  │     ├─ Question text not empty? ✓              │     │
│  │     ├─ Type selected? ✓                        │     │
│  │     ├─ Marks > 0? ✓                            │     │
│  │     ├─ Correct answer selected? ✓              │     │
│  │     └─ Options filled (if MCQ)? ✓              │     │
│  └────────┬───────────────────────────────────────┘     │
│           │ All validations pass                       │
│           ▼                                             │
│  ┌────────────────────────────────────────────────┐     │
│  │  4. Backend: POST /quiz/add_question/          │     │
│  │     ├─ Create Question record:                 │     │
│  │     │  ├─ quiz_id (from URL)                   │     │
│  │     │  ├─ question_text                        │     │
│  │     │  ├─ question_type                        │     │
│  │     │  ├─ marks                                │     │
│  │     │  └─ order (auto-incremented)             │     │
│  │     │                                          │     │
│  │     └─ For each option:                        │     │
│  │        ├─ Create QuestionOption record:        │     │
│  │        │  ├─ question_id (FK)                  │     │
│  │        │  ├─ option_text                       │     │
│  │        │  └─ is_correct (boolean)              │     │
│  │        └─ Ensure only 1 option is_correct      │     │
│  │                                                │     │
│  │     Return {success: true, question_id: X}    │     │
│  └────────┬───────────────────────────────────────┘     │
│           │                                             │
│           ▼                                             │
│  ┌────────────────────────────────────────────────┐     │
│  │  5. Frontend: Question Added to List           │     │
│  │     ├─ Modal closes                            │     │
│  │     ├─ Question appears in questions list      │     │
│  │     ├─ Question counter increments             │     │
│  │     ├─ Enable Preview button (if Q >= 1)       │     │
│  │     ├─ Enable Publish button (if Q >= 1)       │     │
│  │     └─ "Add Question" button ready again       │     │
│  └────────┬───────────────────────────────────────┘     │
│           │                                             │
│           ▼                                             │
│  ┌────────────────────────────────────────────────┐     │
│  │  6. Teacher can:                               │     │
│  │     ├─ Click "Add Question" again (loop)       │     │
│  │     ├─ Click "Edit" to modify question         │     │
│  │     ├─ Click "Delete" to remove question       │     │
│  │     └─ Click "Preview" to see quiz             │     │
│  └────────┬───────────────────────────────────────┘     │
│           │                                             │
│           └─► Repeat steps 1-6 for more questions      │
└────────────────────────────────────────────────────────┘
         │
         │ (After all questions added)
         ▼
┌───────────────────────────────────┐
│  Final Quiz Summary               │
│  ├─ Title: [Quiz name]            │
│  ├─ Questions: [count]            │
│  ├─ Total Marks: [sum]            │
│  ├─ Duration: [minutes]           │
│  ├─ Passing Score: [percentage]   │
│  └─ Status: DRAFT (not published) │
└────────┬────────────────────────┘
         │
         ▼ Teacher clicks "Preview"
┌───────────────────────────────────┐
│  Quiz Preview (Read-Only)         │
│  ├─ Shows all questions in order  │
│  ├─ Shows options for each Q      │
│  ├─ Highlights correct answers    │
│  ├─ Shows marks per question      │
│  └─ "Close Preview" button        │
└────────┬────────────────────────┘
         │ Teacher closes preview & is satisfied
         ▼
┌───────────────────────────────────┐
│  Teacher clicks "Publish Quiz"    │
│  ├─ Confirmation modal appears    │
│  └─ "Confirm Publish" button      │
└────────┬────────────────────────┘
         │ Teacher confirms
         ▼
┌──────────────────────────────────────────────────┐
│  Final Validation Before Publishing              │
│  ├─ At least 1 question? ✓                       │
│  ├─ All required fields filled? ✓                │
│  ├─ Duration > 0? ✓                              │
│  ├─ Passing score ≤ 100? ✓                       │
│  └─ All validations pass ✓                       │
└────────┬───────────────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────────────┐
│  Backend: POST /quiz/publish/                    │
│  ├─ Verify quiz belongs to teacher               │
│  ├─ Update Quiz record:                          │
│  │  ├─ status = "published"                      │
│  │  └─ published_at = NOW()                      │
│  └─ Return {success: true, message: "..."}       │
└────────┬───────────────────────────────────────┘
         │
         ▼
┌───────────────────────────────────────────────┐
│  SUCCESS! Quiz Now Published                  │
│  ├─ Quiz visible to all students              │
│  ├─ Students can start attempting quiz        │
│  ├─ Teacher can view results & analytics      │
│  └─ "Back to Dashboard" button                │
└─────────────────────────────────────────────┘
```

### 3. Proctoring Violation Detection Flow

```
┌────────────────────────────────────────────────────────────────────────────┐
│              PROCTORING VIOLATION DETECTION & LOGGING WORKFLOW              │
└────────────────────────────────────────────────────────────────────────────┘

                    ┌──────────────────────────────┐
                    │  Student Taking Quiz Page    │
                    │  (quiz_attempt.html active)  │
                    └──────────┬───────────────────┘
                               │
                    ┌──────────▼────────────┐
                    │ Proctoring Monitors  │
                    │ All Active            │
                    └──────────┬────────────┘
                               │
         ┌─────────────────────┼─────────────────────┐
         │                     │                     │
         ▼                     ▼                     ▼
    ┌────────────┐    ┌──────────────┐    ┌──────────────────┐
    │ Tab Switch │    │ Window Blur  │    │ Dev Tools Block  │
    │ Detection  │    │ Detection    │    │ & Right Click    │
    └──────┬─────┘    └──────┬───────┘    └─────────┬────────┘
           │                 │                      │
           │                 │                      │
      ┌────▼──────────┐  ┌───▼──────────┐  ┌────────▼────────┐
      │ document.    │  │ blur event   │  │ F12, Ctrl+Sh..  │
      │ hidden ==    │  │ fires when   │  │ keys intercepted│
      │ true?        │  │ window loses │  │ Right-click     │
      │              │  │ focus        │  │ prevented       │
      └────┬──────────┘  └───┬──────────┘  └────────┬────────┘
           │ YES            │ YES                  │ YES
           │                │                      │
           ▼                ▼                      ▼
      ┌──────────────────────────────────────────────────────┐
      │  Violation Detected!                                 │
      │  ├─ violation_type identified                        │
      │  ├─ timestamp recorded                               │
      │  └─ Browser IP (if available) noted                  │
      └──────────┬───────────────────────────────────────────┘
                 │
                 ▼
      ┌──────────────────────────────────────────────────────┐
      │  Show User Warning/Modal                             │
      │  ├─ "Tab switch detected!" (for tab_switch)          │
      │  ├─ "Keep window focused!" (for window_blur)         │
      │  ├─ "Dev tools disabled!" (for dev_tools)            │
      │  └─ Violation count updated (X/3)                    │
      └──────────┬───────────────────────────────────────────┘
                 │
                 ▼
      ┌──────────────────────────────────────────────────────┐
      │  JavaScript AJAX POST to Server                      │
      │  URL: /proctoring/log_violation/                     │
      │  Data: {                                             │
      │    attempt_id: 123,                                  │
      │    violation_type: "tab_switch",                     │
      │    detected_at: timestamp                            │
      │  }                                                   │
      └──────────┬───────────────────────────────────────────┘
                 │
                 │ HTTP POST Request
                 │
      ┌──────────▼───────────────────────────────────────────┐
      │  Backend: proctoring/views.py                         │
      │  log_violation_api() function:                        │
      │                                                       │
      │  1. Verify Request:                                  │
      │     ├─ Is user authenticated?                        │
      │     ├─ Does attempt exist?                           │
      │     └─ Is attempt "in_progress"?                     │
      │                                                       │
      │  2. Extract Data:                                    │
      │     ├─ attempt_id from request                       │
      │     ├─ violation_type from request                   │
      │     ├─ IP address from request.META['...']           │
      │     └─ User-Agent from request.META['...']           │
      │                                                       │
      │  3. Create Violation Record:                         │
      │     ├─ Violation.objects.create(                     │
      │     │   attempt_id = attempt_id,                     │
      │     │   violation_type = violation_type,             │
      │     │   detected_at = NOW(),                         │
      │     │   ip_address = extracted_ip,                   │
      │     │   user_agent = extracted_ua                    │
      │     │ )                                              │
      │     └─ Violation record saved to DB                  │
      │                                                       │
      │  4. Count Violations for Attempt:                    │
      │     └─ violation_count = Violation.objects.filter(   │
      │         attempt_id = attempt_id                      │
      │        ).count()                                     │
      │                                                       │
      │  5. Check Auto-Submit Condition:                     │
      │     if violation_count >= 3:                         │
      │         ├─ TRIGGER AUTO-SUBMIT:                      │
      │         │  ├─ Calculate score immediately            │
      │         │  ├─ Set attempt.status = "auto_submitted"  │
      │         │  ├─ Set attempt.end_time = NOW()           │
      │         │  ├─ Save attempt to DB                     │
      │         │  └─ Mark all unanswered as wrong           │
      │         │                                            │
      │         └─ Return: {                                 │
      │             success: true,                           │
      │             violation_count: 3,                      │
      │             auto_submit: true,                       │
      │             redirect_url: '/attempt/results/123/'    │
      │           }                                          │
      │     else:                                            │
      │         └─ Return: {                                 │
      │             success: true,                           │
      │             violation_count: X,                      │
      │             auto_submit: false                       │
      │           }                                          │
      └──────────┬───────────────────────────────────────────┘
                 │
                 │ JSON Response
                 │
      ┌──────────▼───────────────────────────────────────────┐
      │  Frontend: JavaScript Processes Response             │
      │                                                       │
      │  if auto_submit == false:                            │
      │    ├─ Update violation counter badge (1/3, 2/3, etc) │
      │    ├─ Keep quiz active                               │
      │    ├─ Continue monitoring                            │
      │    └─ Student can continue quiz                      │
      │                                                       │
      │  else if auto_submit == true:                        │
      │    ├─ Show alert: "Quiz auto-submitted due to..."    │
      │    ├─ Disable all quiz controls                      │
      │    ├─ Disable submit button                          │
      │    ├─ Stop timer                                     │
      │    ├─ Redirect to results page:                      │
      │    │  └─ window.location.href = redirect_url         │
      │    └─ Display results immediately                    │
      └──────────┬───────────────────────────────────────────┘
                 │
                 └─► Continue Monitoring (if not auto-submitted)
                     OR Redirect to Results (if auto-submitted)
```

### 4. Data Model Relationships

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    DATABASE ENTITY RELATIONSHIPS                             │
└─────────────────────────────────────────────────────────────────────────────┘

                          ┌──────────────────┐
                          │   users_user     │
                          ├──────────────────┤
                          │ id (PK)          │
                          │ username         │
                          │ email            │
                          │ password_hash    │
                          │ is_active        │
                          │ date_joined      │
                          └────────┬─────────┘
                                   │
                ┌──────────────────┼──────────────────┐
                │                  │                  │
       1:1 ┌────▼─────────────┐   │         1:N      │
           │ userprofile      │   │  ┌──────────────▼───────────┐
           ├──────────────────┤   │  │  quiz_quiz               │
           │ id (PK)          │   │  ├──────────────────────────┤
           │ user_id (FK,U)   │   │  │ id (PK)                  │
           │ role             │   │  │ title                    │
           │ department       │   │  │ description              │
           │ roll_no          │   │  │ created_by_id (FK)────┐  │
           │ created_at       │   │  │ duration               │  │
           └──────────────────┘   │  │ passing_score          │  │
                                  │  │ shuffle_questions      │  │
                                  │  │ allow_review           │  │
                                  │  │ status                 │  │
                                  │  │ created_at             │  │
                                  │  │ published_at           │  │
                                  │  └──────────┬─────────────┘  │
                                  │             │                 │
                                  │             └─────────────────┘
                                  │                    │
                            1:N ┌─▼─────────────────────────┐
                                │  attempts_attempt         │
                                ├───────────────────────────┤
                                │ id (PK)                   │
                                │ user_id (FK)──┐           │
                                │ quiz_id (FK)──┤           │
                                │ start_time    │           │
                                │ end_time      │           │
                                │ status        │           │
                                │ score         │           │
                                │ time_spent    │           │
                                │ created_at    │           │
                                └────┬──────────┼───────────┘
                                     │          │
                     ┌───────────────▼──┐       │
                     │ 1:N               │       │
        ┌────────────▼──────────────┐   │       │
        │   attempts_answer         │   │       │
        ├───────────────────────────┤   │       │
        │ id (PK)                   │   │       │
        │ attempt_id (FK)────────┐  │   │       │
        │ question_id (FK)────┐  │  │   │       │
        │ answer_text         │  │  │   │       │
        │ created_at          │  │  │   │       │
        └─────────────────────┼──┼──┼───┘       │
                              │  │  │           │
                              │  │  │    ┌──────▼───────────────┐
                              │  │  │    │ proctoring_violation │
                              │  │  │    ├───────────────────────┤
                              │  │  │    │ id (PK)               │
                              │  │  │    │ attempt_id (FK)───┐   │
                              │  │  │    │ violation_type    │   │
                              │  │  │    │ detected_at       │   │
                              │  │  │    │ ip_address        │   │
                              │  │  │    │ user_agent        │   │
                              │  │  │    └───────────────────┘   │
                              │  │  │                             │
                              │  │  └─────────────────────────┐   │
                              │  │                             │   │
                              │  └──────────────┐              │   │
                              │                 │              │   │
                         1:N ┌▼──────────────────▼────┐        │   │
                             │ quiz_question          │        │   │
                             ├────────────────────────┤        │   │
                             │ id (PK)                │        │   │
                             │ quiz_id (FK)───────────┼────────┘   │
                             │ question_text          │            │
                             │ question_type          │            │
                             │ marks                  │            │
                             │ order                  │            │
                             └────────┬───────────────┘            │
                                      │                            │
                                 1:N ┌▼────────────────────────────┤
                                     │ quiz_questionoption         │
                                     ├─────────────────────────────┤
                                     │ id (PK)                     │
                                     │ question_id (FK)            │
                                     │ option_text                 │
                                     │ is_correct                  │
                                     │ order                       │
                                     └─────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                            RELATIONSHIP LEGEND                              │
├─────────────────────────────────────────────────────────────────────────────┤
│ 1:1  = One-to-One    (1 user → 1 profile)                                  │
│ 1:N  = One-to-Many   (1 quiz → many attempts)                              │
│ FK   = Foreign Key   (creates relationship)                                │
│ PK   = Primary Key   (unique identifier)                                   │
│ U    = Unique        (no duplicates allowed)                               │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5. Request-Response Cycle Diagram

```
┌────────────────────────────────────────────────────────────────────────────┐
│              TYPICAL REQUEST-RESPONSE CYCLE FOR QUIZ ATTEMPT                │
└────────────────────────────────────────────────────────────────────────────┘

                           ┌─────────────────┐
                           │   Web Browser   │
                           │   (Client)      │
                           └────────┬────────┘
                                    │
                ┌───────────────────┼───────────────────┐
                │                   │                   │
                ▼                   ▼                   ▼
         ┌──────────────┐   ┌──────────────┐  ┌──────────────┐
         │  HTTP GET    │   │ HTTP POST    │  │ AJAX POST    │
         │ /attempt/   │   │ /attempt/    │  │ /attempt/    │
         │ <attempt_id>│   │ save_answer/ │  │ submit_quiz/ │
         └──────┬───────┘   └──────┬───────┘  └──────┬───────┘
                │                  │                  │
                │                  │                  │
        ┌───────▼──────────────────▼──────────────────▼──────────┐
        │              Network (HTTP/HTTPS)                       │
        │  ├─ Domain: localhost:8000                             │
        │  ├─ Method: GET, POST                                  │
        │  ├─ Headers: Cookie (session), CSRF token              │
        │  └─ Body: Form data or JSON                            │
        └───────┬──────────────────────────────────────────────┬─┘
                │                                              │
    ┌───────────▼──────────────────────────────────────────────▼────────────┐
    │                      Django Web Server                                │
    │  ┌────────────────────────────────────────────────────────────────┐  │
    │  │  1. URL Routing (urls.py)                                     │  │
    │  │     ├─ Match URL pattern                                      │  │
    │  │     ├─ Extract parameters (attempt_id)                        │  │
    │  │     └─ Route to appropriate view                              │  │
    │  └────────────────────────────────────────────────────────────────┘  │
    │  ┌────────────────────────────────────────────────────────────────┐  │
    │  │  2. View Function Execution (views.py)                        │  │
    │  │     ├─ Authenticate user (check session)                      │  │
    │  │     ├─ Check permissions (is student? is teacher?)            │  │
    │  │     ├─ Retrieve data from database                            │  │
    │  │     ├─ Process business logic                                 │  │
    │  │     │  ├─ Save answer                                        │  │
    │  │     │  ├─ Calculate score                                    │  │
    │  │     │  └─ Log violation                                      │  │
    │  │     └─ Prepare response                                       │  │
    │  └────────────────────────────────────────────────────────────────┘  │
    │  ┌────────────────────────────────────────────────────────────────┐  │
    │  │  3. Database Interaction (ORM)                                │  │
    │  │     ├─ SELECT queries (retrieve data)                         │  │
    │  │     │  ├─ Attempt.objects.get(id=123)                        │  │
    │  │     │  ├─ Answer.objects.filter(attempt=...)                 │  │
    │  │     │  └─ QuestionOption.objects.filter(...)                 │  │
    │  │     │                                                         │  │
    │  │     ├─ INSERT queries (create data)                           │  │
    │  │     │  ├─ Answer.objects.create(...)                         │  │
    │  │     │  └─ Violation.objects.create(...)                      │  │
    │  │     │                                                         │  │
    │  │     └─ UPDATE queries (modify data)                           │  │
    │  │        ├─ attempt.score = 85                                 │  │
    │  │        └─ attempt.save()                                     │  │
    │  └────────────────────────────────────────────────────────────────┘  │
    │  ┌────────────────────────────────────────────────────────────────┐  │
    │  │  4. Response Generation                                       │  │
    │  │     ├─ For GET requests: Render HTML template                 │  │
    │  │     │  └─ template.render({context})                         │  │
    │  │     │                                                         │  │
    │  │     └─ For AJAX requests: Return JSON                         │  │
    │  │        ├─ {success: true, ...data}                           │  │
    │  │        └─ HTTP 200 or 400/500                                │  │
    │  └────────────────────────────────────────────────────────────────┘  │
    └────────────────────────────────────────────────┬──────────────────────┘
                                                     │
                                    HTTP Response (200 OK)
                                                     │
    ┌────────────────────────────────────────────────▼──────────────────────┐
    │                      Web Browser (Client)                             │
    │  ┌────────────────────────────────────────────────────────────────┐  │
    │  │  Receive Response                                              │  │
    │  │  ├─ Status: 200 OK                                            │  │
    │  │  ├─ Headers: Content-Type (text/html or application/json)     │  │
    │  │  └─ Body: HTML page or JSON data                              │  │
    │  └────────────────────────────────────────────────────────────────┘  │
    │  ┌────────────────────────────────────────────────────────────────┐  │
    │  │  Process Response                                              │  │
    │  │  ├─ If HTML: Render page in browser                           │  │
    │  │  │  ├─ Parse HTML                                            │  │
    │  │  │  ├─ Load CSS (styling)                                    │  │
    │  │  │  ├─ Load JavaScript files                                 │  │
    │  │  │  └─ Display to user                                       │  │
    │  │  │                                                             │  │
    │  │  └─ If JSON: Process with JavaScript                          │  │
    │  │     ├─ Check success flag                                    │  │
    │  │     ├─ Update DOM elements                                   │  │
    │  │     ├─ Show success/error message                            │  │
    │  │     └─ Redirect (if needed)                                  │  │
    │  └────────────────────────────────────────────────────────────────┘  │
    └─────────────────────────────────────────────────────────────────────┘
```

---

## Performance Optimization Diagrams

### 6. Database Query Optimization Pattern

```
┌────────────────────────────────────────────────────────────────────────────┐
│         QUERY OPTIMIZATION: N+1 PROBLEM & SOLUTIONS                         │
└────────────────────────────────────────────────────────────────────────────┘

PROBLEM: N+1 Query (Inefficient)
─────────────────────────────────

Get all attempts for a quiz:
┌────────────────────────────────┐
│ Attempt 1                       │  1 Query: SELECT * FROM attempts WHERE quiz_id=5
│ ├─ Get User: John              │  N Queries: SELECT * FROM users WHERE id=X (for each)
│                                │
│ Attempt 2                       │  Total: 1 + N queries = 1 + 100 = 101 queries ❌
│ ├─ Get User: Jane              │
│                                │  ⏱️ Slow! Database overhead
│ Attempt 3                       │
│ ├─ Get User: Bob               │
│ ...                            │
│ Attempt 100                     │
│ └─ Get User: Alice             │
└────────────────────────────────┘


SOLUTION 1: select_related() (For FK relationships)
──────────────────────────────────────────────────

Code:
  attempts = Attempt.objects.select_related('user').filter(quiz_id=5)

Result:
┌────────────────────────────────┐
│ 1 Query with JOIN:             │  SELECT attempts.*, users.*
│ SELECT attempts.*, users.*     │  FROM attempts
│ FROM attempts                  │  LEFT JOIN users ON attempts.user_id = users.id
│ LEFT JOIN users                │  WHERE attempts.quiz_id = 5
│ WHERE quiz_id = 5              │
│                                │  ✅ Fast! Single database hit
└────────────────────────────────┘


SOLUTION 2: prefetch_related() (For reverse FK & many-to-many)
──────────────────────────────────────────────────────────────

Code:
  quizzes = Quiz.objects.prefetch_related('attempt_set').all()

Result:
┌────────────────────────────────┐
│ 2 Queries (separate):          │  Query 1: SELECT * FROM quizzes
│ 1. Get all quizzes             │  Query 2: SELECT * FROM attempts WHERE quiz_id IN (...)
│ 2. Get all attempts in batches │
│ (Python merges results)        │  ✅ Efficient! Batch loading
└────────────────────────────────┘


SOLUTION 3: Annotate() with Count (For aggregations)
───────────────────────────────────────────────────

Code:
  quizzes = Quiz.objects.annotate(
      attempt_count=Count('attempt'),
      avg_score=Avg('attempt__score')
  )

Result:
┌────────────────────────────────┐
│ 1 Query with aggregation:      │  SELECT *, COUNT(*), AVG(score)
│ SELECT quizzes.*,              │  FROM attempts GROUP BY quiz_id
│   COUNT(attempts),             │
│   AVG(attempts.score)          │  ✅ Very fast! No Python iteration
│ FROM quizzes                   │
│ LEFT JOIN attempts             │
│ GROUP BY quiz_id               │
└────────────────────────────────┘
```

### 7. Caching Strategy

```
┌────────────────────────────────────────────────────────────────────────────┐
│              CACHING STRATEGY FOR QUIZ PLATFORM                             │
└────────────────────────────────────────────────────────────────────────────┘

Request Timeline:
─────────────────

                    First Request              Subsequent Requests
                    ──────────────              ───────────────────
                          │
                          ▼
              ┌──────────────────────┐
              │ Check Cache          │─────────────────┐
              │ (Redis/Memcached)    │         │       │
              └──────────────────────┘    Not Found  Found!
                          │                   │       │
                    Not Found                 │       │
                          │                   │       ▼
                          ▼                   │   ┌────────────────┐
              ┌──────────────────────┐       │   │ Return Cached  │
              │ Database Query       │       │   │ Data           │
              │ (Expensive!)         │       │   │ (Fast!)        │
              └──────────────────────┘       │   │ ✅             │
                          │                 │   └────────────────┘
                          ▼                 │
              ┌──────────────────────┐      │
              │ Cache Result         │──────┘
              │ TTL: 1 hour          │
              └──────────────────────┘
                          │
                          ▼
              ┌──────────────────────┐
              │ Return to User       │
              └──────────────────────┘

What to Cache:
──────────────
✅ Published quizzes list (TTL: 1 hour)
✅ Quiz questions & options (TTL: 1 hour)
✅ Quiz analytics/statistics (TTL: 30 minutes)
✅ User profile data (TTL: 1 hour)

❌ Don't cache:
   Student scores (real-time needed)
   Current attempts (too volatile)
   User-specific dashboards (personalized)

Cache Invalidation:
───────────────────
When teacher edits quiz:
  1. Update database
  2. Clear cache for this quiz: cache.delete('quiz_5_questions')
  3. Next request fetches fresh data

When new attempt created:
  1. Quiz analytics cache invalidates automatically (expiry)
  OR 2. Manual invalidation: cache.delete('quiz_5_stats')
```

---

## Deployment Architecture Diagram

### 8. Production Deployment Setup

```
┌────────────────────────────────────────────────────────────────────────────┐
│            PRODUCTION DEPLOYMENT ARCHITECTURE (Nginx + Gunicorn)            │
└────────────────────────────────────────────────────────────────────────────┘

                               ┌──────────────────┐
                               │   Internet Users │
                               │   (HTTPS)        │
                               └────────┬─────────┘
                                        │
                                        ▼
                        ┌───────────────────────────────┐
                        │   Nginx Web Server            │
                        │   (Reverse Proxy)             │
                        ├───────────────────────────────┤
                        │ Port: 80, 443 (HTTPS)         │
                        │ Role: Load balance, caching   │
                        │ SSL/TLS termination           │
                        │ Static file serving           │
                        └────────────┬────────────────┘
                                     │
                    ┌────────────────┼────────────────┐
                    │                │                │
              Port  8000        Port 8001        Port 8002
                    │                │                │
        ┌───────────▼────┐  ┌────────▼──────┐  ┌────────▼──────┐
        │  Gunicorn      │  │  Gunicorn     │  │  Gunicorn     │
        │  Worker 1      │  │  Worker 2     │  │  Worker 3     │
        ├────────────────┤  ├───────────────┤  ├───────────────┤
        │ Django App     │  │ Django App    │  │ Django App    │
        │ (WSGI)         │  │ (WSGI)        │  │ (WSGI)        │
        │ ✓ Handle       │  │ ✓ Handle      │  │ ✓ Handle      │
        │   requests     │  │   requests    │  │   requests    │
        │ ✓ Process      │  │ ✓ Process     │  │ ✓ Process     │
        │   logic        │  │   logic       │  │   logic       │
        └────────┬───────┘  └────────┬──────┘  └────────┬──────┘
                 │                   │                  │
                 └───────────────────┼──────────────────┘
                                     │
                        ┌────────────▼──────────────┐
                        │  PostgreSQL Database      │
                        ├───────────────────────────┤
                        │ ├─ users                  │
                        │ ├─ quizzes               │
                        │ ├─ questions             │
                        │ ├─ attempts              │
                        │ ├─ answers               │
                        │ ├─ violations            │
                        │ └─ sessions              │
                        │                          │
                        │ Port: 5432               │
                        │ Backup: Daily at 2 AM    │
                        │ Replication: Standby     │
                        └──────────────────────────┘

Separate Components:
────────────────────
                   ┌─────────────────┐
                   │  Redis Cache    │
                   │  (Optional)     │
                   │ Port: 6379      │
                   │ TTL: auto       │
                   └─────────────────┘

                   ┌─────────────────┐
                   │  Static Files   │
                   │  CDN / S3       │
                   │ (Images, CSS)   │
                   └─────────────────┘

                   ┌─────────────────┐
                   │  Log Server     │
                   │  (ELK Stack)    │
                   │ Monitor: Django │
                   │ Nginx, Gunicorn │
                   └─────────────────┘
```

---

**This comprehensive documentation provides:**
- ✅ Complete system architecture
- ✅ Detailed workflow diagrams for all major features
- ✅ Database schema and relationships
- ✅ API reference
- ✅ Installation & deployment guides
- ✅ Performance optimization strategies
- ✅ Troubleshooting guide
- ✅ Best practices

**Date Created**: May 11, 2026
**Version**: 1.0.0
**Status**: Complete & Production Ready ✨
