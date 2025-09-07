from django.urls import path
from .views import *

urlpatterns = [
    
    path('products/', product_list, name='product_list'),
    path('add-user/', user_form_view, name='UserForm'),
    path('home/', home, name='home'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('success_page/', success_page, name='success_page'),
    path ('aboutview/', AboutView.as_view(), name='AboutView'),
    path("student_list/", StudentListView.as_view(), name="student-list"),
    path("student/create/", StudentCreateView.as_view(), name="student-create"),
    path("student/update/<int:pk>/", StudentUpdateView.as_view(), name="student-update"),
    path("student/delete/<int:pk>/", StudentDeleteView.as_view(), name="student-delete"),
    path("student/detail/<int:pk>/", StudentDetailView.as_view(), name="student-detail"),
    path("school/stats/", school_stats, name="school-stats"),
    path("students/filtered/", filtered_students, name="filtered-students"),
    path("students/big-schools/", students_in_big_schools, name="students-big-schools"),
    path('form/', UserFormView.as_view(), name='UserFormView'),
    path("register/", register, name="register"),
    path("login/", user_login, name="login"),
    path("logout/", user_logout, name="logout"),
    path("dashboard/", dashboard, name="dashboard"),
    path("restricted/", restricted_view, name="restricted"),
]
