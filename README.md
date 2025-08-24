# Django Practice Project

This is a basic Django project to setup a Django project and host HTML files using Django.

## Project Overview

This Django project demonstrates how to:
- Set up a Django development environment
- Create a Django project and app
- Configure URL routing
- Create and serve HTML templates
- Handle basic views and models

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for version control)

## Step-by-Step Setup Instructions

### 1. Create and Activate Virtual Environment

```bash
# Navigate to your project directory
cd /path/to/your/project

# Create a virtual environment
python3 -m venv .venv

# Activate the virtual environment
# On Linux/Mac:
source .venv/bin/activate
# On Windows:
# .venv\Scripts\activate
```

### 2. Install Django and Dependencies

```bash
# Make sure your virtual environment is activated
# Install Django and other dependencies
pip install -r requirements.txt

# Or install Django directly
pip install Django
```

### 3. Create Django Project

```bash
# Create a new Django project
django-admin startproject myproject .

# This creates the following structure:
# myproject/
# ├── manage.py
# ├── myproject/
# │   ├── __init__.py
# │   ├── settings.py
# │   ├── urls.py
# │   └── wsgi.py
```

### 4. Create Django App

```bash
# Create a new Django app
python manage.py startapp onboarding

# This creates the following structure:
# onboarding/
# ├── __init__.py
# ├── admin.py
# ├── apps.py
# ├── models.py
# ├── tests.py
# └── views.py
```

### 5. Configure Settings

Edit `myproject/settings.py`:

```python
# Add your app to INSTALLED_APPS
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'onboarding',  # Add your app here
]

# Configure templates directory
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        # ... rest of the configuration
    },
]
```

### 6. Create Views

Edit `onboarding/views.py`:

```python
from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')

def login(request):
    return render(request, 'login.html')
```

### 7. Create URL Configuration

Edit `myproject/urls.py`:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('onboarding.urls')),
]
```

Create `onboarding/urls.py`:

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login, name='login'),
]
```

### 8. Create HTML Templates

Create `onboarding/templates/` directory and add HTML files:

`onboarding/templates/home.html`:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Django Practice - Home</title>
</head>
<body>
    <h1>Welcome to Django Practice!</h1>
    <p>This is a basic Django project.</p>
    <a href="{% url 'login' %}">Login</a>
</body>
</html>
```

`onboarding/templates/login.html`:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Django Practice - Login</title>
</head>
<body>
    <h1>Login Page</h1>
    <form>
        <label>Username:</label>
        <input type="text" name="username"><br><br>
        <label>Password:</label>
        <input type="password" name="password"><br><br>
        <button type="submit">Login</button>
    </form>
    <a href="{% url 'home' %}">Back to Home</a>
</body>
</html>
```

### 9. Run Database Migrations

```bash
# Create initial database
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser
```

### 10. Run Development Server

```bash
# Start the development server
python manage.py runserver

# The server will start at http://127.0.0.1:8000/
```

### 11. Access Your Application

- Home page: http://127.0.0.1:8000/
- Login page: http://127.0.0.1:8000/login/
- Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
django-practice/
├── .venv/                 # Virtual environment
├── myproject/            # Django project settings
│   ├── __init__.py
│   ├── settings.py       # Project configuration
│   ├── urls.py          # Main URL configuration
│   └── wsgi.py          # WSGI configuration
├── onboarding/           # Django app
│   ├── __init__.py
│   ├── admin.py         # Admin interface
│   ├── apps.py          # App configuration
│   ├── models.py        # Database models
│   ├── views.py         # View functions
│   ├── urls.py          # App URL configuration
│   └── templates/       # HTML templates
│       ├── home.html
│       └── login.html
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Common Commands

```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start development server
python manage.py runserver

# Collect static files (for production)
python manage.py collectstatic
```

## Next Steps

- Add more views and templates
- Implement user authentication
- Add database models
- Create forms for data input
- Add CSS styling to your templates
- Deploy to production server

## Troubleshooting

- **Port already in use**: Change port with `python manage.py runserver 8001`
- **Template not found**: Check `TEMPLATES` setting and template directory structure
- **Import errors**: Ensure virtual environment is activated and dependencies are installed
- **Database errors**: Run `python manage.py migrate` to create database tables

## Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/)
- [Django Templates](https://docs.djangoproject.com/en/stable/topics/templates/)
