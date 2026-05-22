from django.urls import path
from . views import *
from django.conf.urls.static import static
from django.conf import settings
from courses.views import *


# urlpatterns = [

#     path('', home, name='home'),
#     path('register/', register_view, name='register'),
#     path('login/', login_view, name='login'),
#     path('logout/', logout_view, name='logout'),
#     path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
#     path('staff-dashboard/', staff_dashboard, name='staff_dashboard'),
#     path('student-dashboard/', student_dashboard, name='student_dashboard'),
#     path('create-staff/', create_staff, name='create_staff'),

# ]

urlpatterns = [
    path('', home, name='home'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('staff-dashboard/', staff_dashboard, name='staff_dashboard'),
    path('student-dashboard/', student_dashboard, name='student_dashboard'),
    path('create-staff/', create_staff, name='create_staff'),

    # courses URLs
    path('courses/', course_list, name='course_list'),
    path('create-course/', create_course, name='create_course'),
    path('update-course/<int:id>/', update_course, name='update_course'),
    path('delete-course/<int:id>/', delete_course, name='delete_course'),
    path('enroll/<int:id>/', enroll_course, name='enroll_course'),
    path('course/<int:id>/', course_detail, name='course_detail'),
    path('assignment/create/<int:course_id>/', create_assignment, name='create_assignment'),
    path('assignment/delete/<int:assignment_id>/', delete_assignment, name='delete_assignment'),
    path('exam/create/<int:course_id>/', create_exam, name='create_exam'),
    path('exam/<int:exam_id>/add-question/', add_question, name='add_question'),
    path('exam/start/<int:exam_id>/', start_exam, name='start_exam'),
    path('exam/<int:exam_id>/submit/',submit_exam,name='submit_exam'),
    path('question/delete/<int:question_id>/',delete_question,name='delete_question'),

    path('exam/<int:exam_id>/edit/', edit_exam, name='edit_exam'),

    path('exam/<int:exam_id>/delete/', delete_exam, name='delete_exam'),
    path('question/edit/<int:question_id>/',edit_question,name='edit_question'),
    path('exam/<int:exam_id>/questions/',view_questions,name='view_questions'),
    path('add-video/<int:course_id>/',add_video,name='add_video'),
    path('videos/<int:course_id>/',course_videos,name='course_videos'),
    path('delete-video/<int:video_id>/',delete_video,name='delete_video'),

]

urlpatterns += static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)