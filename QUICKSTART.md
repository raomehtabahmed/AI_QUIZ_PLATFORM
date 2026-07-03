# QuizTech - Quick Start Guide

## 🚀 Getting Started in 3 Minutes

### Step 1: Activate Virtual Environment
```bash
cd /Users/applemachome/Documents/AI_QUIZ_PLATFORM
source venv/bin/activate
```

### Step 2: Start Django Development Server
```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

### Step 3: Access the Application

**Open in Browser:**
- Application: http://localhost:8000/
- Admin Panel: http://localhost:8000/admin/

## 👤 Test Accounts

### Student Account #1
- **Username**: `john_doe`
- **Password**: `password123`
- **Roll No**: CS-21-001

### Student Account #2
- **Username**: `jane_smith`
- **Password**: `password123`
- **Roll No**: CS-21-002

### Teacher Account
- **Username**: `dr_wilson`
- **Password**: `password123`

### Admin Account
- **Username**: `admin`
- **Password**: `admin123`

## 📚 What to Try

### As a Student
1. ✅ Log in with `john_doe` / `password123`
2. 📊 View dashboard with stats and available quizzes
3. 🎯 Click "Start Quiz" on "Introduction to Python"
4. ⏱️ Take the quiz (timer will count down)
5. ⚠️ Try switching tabs - proctoring will detect it!
6. 📈 Submit quiz and view results

### As a Teacher
1. ✅ Log in with `dr_wilson` / `password123`
2. 👨‍🏫 See your quizzes in dashboard
3. ➕ Click "Create New Quiz" to build a new one
4. ❓ Add questions dynamically
5. 🚀 Publish and release to students

### As an Admin
1. ✅ Log in to `/admin/` with `admin` / `admin123`
2. 👥 Manage users and roles
3. 📊 View system statistics
4. 🔍 Check violation logs

## 🎨 UI Features

### Dark Mode Glassmorphism Design
- Navy background (#0a0f1e)
- Frosted glass panels with blur effect
- Blue (#3b82f6) and Purple (#7c3aed) accents
- Green (#22c55e) for success, Red (#ef4444) for danger
- Responsive grid layouts

### Premium Typography
- Headings: Syne font (bold, modern)
- Body: Inter font (clean, readable)
- Loaded from Google Fonts CDN

## 🛡️ Proctoring Features

When taking a quiz, the system monitors:
- ✋ **Tab Switches**: Switching to another tab
- 👀 **Window Blur**: Clicking outside the quiz window
- ⌨️ **Developer Tools**: Trying to open F12/DevTools
- 🖱️ **Right Click**: Attempting context menu

Each violation is logged. **After 3 violations, quiz auto-submits.**

## 📁 Project Structure

```
AI_QUIZ_PLATFORM/
├── manage.py                  # Django command runner
├── db.sqlite3                 # Database file
├── requirements.txt           # Python dependencies
├── README.md                  # Full documentation
├── sample_data.py            # Sample data script
├── quiz_platform/            # Project settings
├── users/                    # Auth & user profiles
├── quiz/                     # Quiz management
├── attempts/                 # Quiz attempts
├── proctoring/               # Proctoring system
├── templates/                # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── student/
│   ├── teacher/
│   └── admin/
└── static/                   # Static files
    └── js/
        └── proctoring.js
```

## 🔧 Common Commands

```bash
# Check for errors
python manage.py check

# Create database migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create/import sample data
python manage.py shell < sample_data.py

# Run development server
python manage.py runserver

# Run with specific port
python manage.py runserver 0.0.0.0:8080

# Open Django shell
python manage.py shell

# Create superuser
python manage.py createsuperuser

# Display all routes
python manage.py show_urls
```

## 🐛 Troubleshooting

### Port 8000 Already in Use
```bash
python manage.py runserver 8080
```

### Database Issues
```bash
# Reset database (WARNING: deletes all data)
rm db.sqlite3
python manage.py migrate
python manage.py shell < sample_data.py
```

### Module Not Found
```bash
# Ensure virtual environment is active
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Static Files Issues
```bash
python manage.py collectstatic
```

## 📝 API Testing

### Test Login
```bash
curl -X POST http://localhost:8000/login/ \
  -d "username=john_doe&password=password123"
```

### Test Quiz Submission
```bash
curl -X POST http://localhost:8000/attempt/1/submit/ \
  -H "Content-Type: application/json" \
  -H "X-CSRFToken: YOUR_TOKEN" \
  -d '{}'
```

## 🌐 Browser Compatibility

- ✅ Chrome/Chromium (recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ⚠️ Mobile browsers (limited proctoring)

## 🎯 Next Steps

1. **Create a Quiz**: Log in as teacher, create questions
2. **Take a Quiz**: Log in as student, attempt quiz
3. **Review Results**: Check scores and violations
4. **Customize Colors**: Edit Tailwind config in base.html
5. **Add Requirements**: Extend models as needed

## 📖 Learning Resources

- Django Docs: https://docs.djangoproject.com/
- Tailwind CSS: https://tailwindcss.com/
- SQLite: https://sqlite.org/
- JavaScript MDN: https://developer.mozilla.org/

## ⚡ Performance Tips

1. Add caching for quizzes
2. Paginate large results
3. Optimize images with compression
4. Use database indexing for frequently queried fields
5. Enable gzip compression on server

## 🔐 Security Reminders

- ⚠️ Change SECRET_KEY for production
- ⚠️ Set DEBUG = False in production
- ⚠️ Use HTTPS in production
- ⚠️ Validate all user inputs
- ⚠️ Never commit secrets to git

## 🎓 Educational Use

This platform is perfect for:
- Educational institutions
- Online courses
- Certification exams
- Skill assessments
- Employee training
- Competitive exams with proctoring

## 📞 Support

- Check README.md for full documentation
- Review test data in sample_data.py
- Check Django error logs in console
- Review browser console for JS errors

---

**Happy Learning with QuizTech! 🎓✨**
