# To-Do List Web Application Using Django

**In-Class Assignment**  
A clean, beginner-friendly To-Do List web application built with Django, Python, HTML, CSS, and SQLite.

---

## 📌 Features

- **Home Page**: Displays all tasks in a structured table.
- **Add Task**: Form with Title and Description inputs.
- **Task Attributes**: Shows Title, Description, Done status, Created date/time, and Actions.
- **Edit Task**: Update details of existing tasks.
- **Mark Complete/Pending**: One-click status toggle directly from the task list.
- **Delete Task**: Safely remove tasks with confirmation dialog.
- **Empty State**: Displays `"No tasks yet."` when the task list is empty.
- **Visual Distinction**: Completed tasks are clearly differentiated from pending tasks with visual indicators and styling.
- **CSRF Protection**: All POST operations are protected using Django's CSRF tokens.

---

## 🛠️ Tech Stack

- **Backend**: Python 3, Django (Function-Based Views, Models, Forms, URL routing)
- **Frontend**: HTML5, CSS3, Django Template Language (DTL)
- **Database**: SQLite (Default Django database)

---

## 📁 Project Structure

```text
.
├── manage.py
├── requirements.txt
├── .gitignore
├── README.md
├── db.sqlite3
├── todo_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── tasks/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   ├── 0001_initial.py
    │   └── __init__.py
    ├── static/
    │   └── tasks/
    │       └── css/
    │           └── style.css
    └── templates/
        └── tasks/
            ├── base.html
            ├── task_list.html
            └── task_form.html
```

---

## 🚀 How to Run the Project Locally

### 1. Prerequisites
Ensure Python is installed on your system:
```bash
python3 --version
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Apply Database Migrations
```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

### 4. Start the Django Development Server
```bash
python3 manage.py runserver
```

Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

---

## 🧪 Running Automated Tests

Run Django's built-in test suite to verify all CRUD functionalities and views:
```bash
python3 manage.py test
```

---

## 📤 GitHub Submission Commands

Follow these exact commands in your terminal to initialize Git and push the project to your GitHub repository:

```bash
# 1. Initialize a new Git repository
git init

# 2. Stage all project files
git add .

# 3. Create your initial commit
git commit -m "Complete Django To-Do List in-class assignment"

# 4. Set the main branch
git branch -M main

# 5. Link your remote GitHub repository (replace with your repository URL)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git

# 6. Push the code to GitHub
git push -u origin main
```
# django-to-do-list
