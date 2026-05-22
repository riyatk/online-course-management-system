from django.urls import path
from . views import *
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('courses/', course_list, name='course_list'),
    path('create-course/', create_course, name='create_course'),
    path('update-course/<int:id>/', update_course, name='update_course'),
    path('delete-course/<int:id>/', delete_course, name='delete_course'),
    path('enroll/<int:id>/', enroll_course, name='enroll_course'),
    path('course/<int:id>/', course_detail, name='course_detail'),


]

urlpatterns += static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)