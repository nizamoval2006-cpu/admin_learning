from django.urls import path
from . import views

app_name = 'firstapp'  

urlpatterns = [
    path('', views.index, name='index'),  
    path('course/', views.CourseListView.as_view(), name='course'),
    path('teachers/', views.TeacherListView.as_view(), name='teachers'),
    path('teacher/<int:pk>/', views.TeacherDetailView.as_view(), name='teacher-detail'),  # <--- ДОБАВЬ ЭТУ СТРОКУ!
    path('course/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),
]
