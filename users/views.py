from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import *
from django.contrib.auth.decorators import login_required
from courses.models import *
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import CustomUser
from django.db.models import Q
# send email
from django.conf import settings
from django.core.mail import send_mail





def home(request):
    # courses = Course.objects.all()[:6] 
    # return render(request, 'home.html', {'courses': courses})
    query = request.GET.get('q')

    if query:
        courses = Course.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )
    else:
        courses = Course.objects.all()[:6]

    return render(request, 'home.html', {'courses': courses})


def register_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')

        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        user.role = 'student'
        user.save()
        send_mail('Welcome to CourseHub Online Learning Platform','Your registration was successful.',settings.EMAIL_HOST_USER,[user.email])
        login(request, user)

        return redirect('student_dashboard')

    return render(request, 'register.html')


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.role == 'admin':
                return redirect('admin_dashboard')

            elif user.role == 'staff':
                return redirect('staff_dashboard')

            else:
                return redirect('student_dashboard')

    return render(request, 'login.html')


@login_required
def create_staff(request):

    # Only admin allowed
    if request.user.role != 'admin':
        return redirect('home')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        # Validation
        if not username or not password:
            messages.error(request, "All fields are required")
            return redirect('create_staff')

        # Check existing username
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('create_staff')

        # Create staff
        staff = CustomUser.objects.create_user(
            username=username,
            password=password
        )

        staff.role = 'staff'
        staff.save()

        messages.success(request, "Staff created successfully")

        return redirect('admin_dashboard')

    return render(request, 'create_staff.html')



@login_required
def logout_view(request):

    logout(request)

    return redirect('login')




@login_required
def admin_dashboard(request):

    if request.user.role != 'admin':
        return redirect('home')

    total_students = CustomUser.objects.filter(role='student').count()
    total_staff = CustomUser.objects.filter(role='staff').count()

    total_courses = Course.objects.count()
    total_enrollments = Enrollment.objects.count()

    total_assignments = Assignment.objects.count()
    total_exams = Exam.objects.count()

    context = {
        'total_students': total_students,
        'total_staff': total_staff,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
        'total_assignments': total_assignments,
        'total_exams': total_exams,
    }

    return render(request, 'admin_dashboard.html', context)




@login_required
def staff_dashboard(request):

    if request.user.role != 'staff':
        return redirect('home')

    # Courses created by current staff
    courses = Course.objects.filter(created_by=request.user)
    assignments = Assignment.objects.filter(created_by=request.user)

    total_courses = courses.count()

    total_assignments = Assignment.objects.filter(
        course__created_by=request.user
    ).count()

    total_exams = Exam.objects.filter(
        created_by=request.user
    ).count()

    context = {
        'courses': courses,
        'total_courses': total_courses,
        'total_assignments': total_assignments,
        'total_exams': total_exams,
        'assignments':assignments
    }

    return render(request, 'staff_dashboard.html', context)



@login_required
def student_dashboard(request):

    if request.user.role != 'student':
        return redirect('home')

    enrollments = Enrollment.objects.filter(
        student=request.user
    )

    courses = [enrollment.course for enrollment in enrollments]

    total_courses = len(courses)

    context = {
        'courses': courses,
        'total_courses': total_courses,
    }

    return render(request, 'student_dashboard.html', context)
