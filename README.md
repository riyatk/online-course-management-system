# Online Course Management System (OCMS)

A Django-based Online Course Management System with:

- Student authentication
- Staff/Admin dashboards
- Course management
- Video lessons with day-wise unlocking
- Assignments
- Exams & MCQs
- Enrollment system
- Search functionality


# Features

## Student
- Register/Login
- Enroll in courses
- Watch videos
- Attend exams

## Staff
- Create courses
- Upload videos
- Add assignments
- Add exams
- Manage course content

## Admin
- Manage staff
- Monitor enrollments
- Dashboard analytics


# Tech Stack
- Python
- Django
- SQLite
- Bootstrap 5
- HTML/CSS
- JavaScript


# Project Setup

## 1. Clone Repository
git clone <your-github-link>


## 2. Create Virtual Environment
python -m venv firstenv

## 3. Activate Virtual Environment

### Windows
firstenv\Scripts\activate

### Linux/Mac
source firstenv/bin/activate

## 4. Install Requirements
pip install -r requirements.txt

## 5. Run Migrations
py manage.py makemigrations
py manage.py migrate

## 6. Create Superuser
py manage.py createsuperuser

## 7. Run Server
py manage.py runserver

# Admin Login
Username: riya
Password: 123

# Requirements
Django
Pillow

Generate automatically using:
pip freeze > requirements.txt

# Project Structure


onlinecourse/
│
├── courses/
├── templates/
├── static/
├── media/
├── manage.py
└── requirements.txt



# Github Submission

- Github Repository Link
- README.md
- requirements.txt

# Future Improvements

- Certificates
- Payment gateway
- Live classes

