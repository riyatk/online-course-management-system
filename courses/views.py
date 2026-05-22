from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.contrib import messages
from datetime import date
import ollama
from . models import *
from . forms import *

@login_required
def create_course(request):


    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.created_by = request.user
            course.save()
            messages.success(request, "Course created successfully")
            return redirect('course_list')
    else:
        form = CourseForm()

    return render(request, 'create_course.html', {'form': form})

def course_list(request):

    query = request.GET.get('q')

    if query:

        courses = Course.objects.filter(
            title__icontains=query
        )

    else:

        courses = Course.objects.all()

    enrolled_courses = []

    if request.user.is_authenticated and request.user.role == 'student':

        enrolled_courses = Enrollment.objects.filter(
            student=request.user
        ).values_list(
            'course_id',
            flat=True
        )

    context = {
        'courses': courses,
        'enrolled_courses': enrolled_courses
    }

    return render(
        request,
        'course_list.html',
        context
    )

@login_required
def course_detail(request, id):
    course = get_object_or_404(Course, id=id)

    reviews = Review.objects.filter(course=course).order_by('-created_at')

    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    user_review = Review.objects.filter(course=course, user=request.user).first()

    if request.method == 'POST':
        if user_review:
            return redirect('course_detail', id=id)

        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.course = course
            review.save()
            return redirect('course_detail', id=id)
    else:
        form = ReviewForm()

    context = {
        'course': course,
        'reviews': reviews,
        'form': form,
        'user_review': user_review,
        'avg_rating': avg_rating,
    }

    return render(request, 'course_detail.html', context)

@login_required
def update_course(request, id):
    course = get_object_or_404(Course, id=id)

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully")
            return redirect('staff_dashboard')
    else:
        form = CourseForm(instance=course)

    return render(request, 'update_course.html', {'form': form})

@login_required
def delete_course(request, id):
    course = get_object_or_404(Course, id=id)

    if request.user != course.created_by or request.user.role != 'admin':
        messages.error(request, "Not allowed")
        return redirect('course_list')

    course.delete()
    return redirect('course_list')

@login_required
def enroll_course(request, id):
    course = get_object_or_404(Course, id=id)

    Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    return redirect('course_list')

@login_required
def create_assignment(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    if request.user != course.created_by:
        messages.error(request, "Not allowed")
        return redirect('course_list')

    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.course = course
            assignment.created_by = request.user
            assignment.save()
            messages.success(request, "Assignment created")
            return redirect('staff_dashboard')
    else:
        form = AssignmentForm()

    return render(request, 'create_assignment.html', {
        'form': form,
        'course': course
    })




@login_required
def delete_assignment(request, assignment_id):

    assignment = get_object_or_404(
        Assignment,
        id=assignment_id,
        created_by=request.user
    )

    assignment_name = assignment.title

    assignment.delete()

    messages.success(
        request,
        f"{assignment_name} deleted successfully!"
    )

    return redirect('staff_dashboard')

@login_required
def create_exam(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    if request.user != course.created_by:
        messages.error(request, "Not allowed")
        return redirect('staff_dashboard')

    if request.method == 'POST':
        form = ExamForm(request.POST)
        if form.is_valid():
            exam = form.save(commit=False)
            exam.course = course
            exam.created_by = request.user
            exam.save()
            return redirect('add_question', exam.id)
    else:
        form = ExamForm()

    return render(request, 'create_exam.html', {'form': form})

@login_required
def add_question(request, exam_id):

    exam = get_object_or_404(Exam, id=exam_id)

    if request.method == 'POST':

        form = QuestionForm(request.POST)

        if form.is_valid():

            question = form.save(commit=False)
            question.exam = exam
            question.save()

            messages.success(request, "Question added successfully ")

            return redirect('add_question', exam_id=exam.id)

    else:
        form = QuestionForm()

    questions = Question.objects.filter(exam=exam)

    context = {
        'form': form,
        'exam': exam,
        'questions': questions
    }

    return render(request, 'add_question.html', context)

@login_required
def start_exam(request, exam_id):

    exam = Exam.objects.get(id=exam_id)
    questions = Question.objects.filter(exam=exam)

    return render(request, 'start_exam.html', {
        'exam': exam,
        'questions': questions
    })

@login_required
def delete_question(request, question_id):

    question = get_object_or_404(
        Question,
        id=question_id
    )

    exam_id = question.exam.id

    question.delete()

    messages.success(request, "Question deleted successfully")

    return redirect('add_question', exam_id=exam_id)

@login_required
def edit_exam(request, exam_id):

    exam = get_object_or_404(
        Exam,
        id=exam_id,
        created_by=request.user
    )

    if request.method == 'POST':

        form = ExamForm(request.POST, instance=exam)

        if form.is_valid():
            form.save()

            messages.success(request, "Exam updated")

            return redirect('staff_dashboard')

    else:
        form = ExamForm(instance=exam)

    return render(request, 'edit_exam.html', {
        'form': form
    })

@login_required
def delete_exam(request, exam_id):

    exam = get_object_or_404(
        Exam,
        id=exam_id,
        created_by=request.user
    )

    exam.delete()

    messages.success(request, "Exam deleted ")

    return redirect('staff_dashboard')

@login_required
def edit_question(request, question_id):

    question = get_object_or_404(
        Question,
        id=question_id
    )

    if request.user != question.exam.created_by:
        messages.error(request, "Not allowed ")
        return redirect('staff_dashboard')

    if request.method == 'POST':

        form = QuestionForm(
            request.POST,
            instance=question
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Question updated successfully"
            )

            return redirect(
                'add_question',
                question.exam.id
            )

    else:

        form = QuestionForm(
            instance=question
        )

    return render(
        request,
        'edit_question.html',
        {
            'form': form,
            'question': question
        }
    )



@login_required
def view_questions(request, exam_id):

    exam = get_object_or_404(
        Exam,
        id=exam_id
    )

    questions = Question.objects.filter(
        exam=exam
    )

    return render(
        request,
        'view_questions.html',
        {
            'exam': exam,
            'questions': questions
        }
    )

# video add


@login_required
def add_video(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    if request.user.role != 'staff':
        return redirect('home')

    form = CourseVideoForm()

    if request.method == 'POST':

        form = CourseVideoForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            video = form.save(commit=False)

            video.course = course

            video.save()
            messages.success(request,'Video uploaded successfully!')

            return redirect('staff_dashboard')

    return render(
        request,
        'add_video.html',
        {
            'form': form,
            'course': course
        }
    )


@login_required
def course_videos(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    enrollment = Enrollment.objects.filter(
        student=request.user,
        course=course
    ).first()

    if not enrollment:
        return redirect('course_list')

    videos = CourseVideo.objects.filter(course=course).order_by('unlock_after_days')

    unlocked_videos = []

    days_passed = (
        date.today() -
        enrollment.enrolled_on.date()
    ).days

    for video in videos:

        unlocked = False

        if days_passed >= video.unlock_after_days:
            unlocked = True
        

        unlocked_videos.append({
            'video': video,
            'unlocked': unlocked
        })

    return render(
        request,
        'course_videos.html',
        {
            'course': course,
            'unlocked_videos': unlocked_videos
        }
    )
@login_required
def delete_video(request, video_id):

    video = get_object_or_404(
        CourseVideo,
        id=video_id
    )

    if request.user.role != 'staff':
        return redirect('home')

    video.delete()

    messages.success(
        request,
        'Video deleted successfully!'
    )

    return redirect('staff_dashboard')



# AI


def get_ai_correct_answer(question):

    prompt = f"""
    Question:
    {question.question_text}

    Choose the correct answer ONLY from these options.

    Options:
    1. {question.option1}
    2. {question.option2}
    3. {question.option3}
    4. {question.option4}

    IMPORTANT:
    Return ONLY one exact option text.
    Do NOT explain.
    Do NOT generate your own answer.
    """

    response = ollama.chat(
        model='llama3.2:1b',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    ai_answer = response['message']['content'].strip()

    return ai_answer

@login_required
def submit_exam(request, exam_id):

    exam = Exam.objects.get(id=exam_id)

    questions = Question.objects.filter(exam=exam)

    results = []

    score = 0

    for q in questions:

        student_answer = request.POST.get(f"q{q.id}")

        ai_correct_answer = get_ai_correct_answer(q)

        clean_ai_answer = ai_correct_answer.lower()

        clean_ai_answer = clean_ai_answer.replace("a.", "")
        clean_ai_answer = clean_ai_answer.replace("b.", "")
        clean_ai_answer = clean_ai_answer.replace("c.", "")
        clean_ai_answer = clean_ai_answer.replace("d.", "")

        clean_ai_answer = clean_ai_answer.strip()

        is_correct = (
            student_answer.lower().strip()
            ==
            clean_ai_answer
        )

        if is_correct:
            score += 1

        results.append({
            'question': q.question_text,
            'student_answer': student_answer,
            'ai_correct_answer': ai_correct_answer,
            'is_correct': is_correct
        })

    return render(request, 'exam_result.html', {
        'results': results,
        'score': score,
        'total': questions.count()
    })


