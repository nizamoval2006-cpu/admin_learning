from django.shortcuts import render
from django.views import generic
from .models import Course, Teacher, Faculty  

def index(request):
    """
    Функция отображения для домашней страницы сайта.
    """

    num_course = Course.objects.all().count()  
    num_teacher = Teacher.objects.all().count()  
    num_faculty = Faculty.objects.all().count()  

    return render(
        request,
        'index.html',
        context={
            'num_course': num_course,
            'num_teacher': num_teacher,
            'num_faculty': num_faculty
        },
    )

class CourseListView(generic.ListView):
    model = Course  

class CourseDetailView(generic.DetailView):
    model = Course  

class TeacherListView(generic.ListView):
    model = Teacher  
    template_name = 'firstapp/teacher_list.html'
    context_object_name = 'teacher_list'

class TeacherDetailView(generic.DetailView):
    model = Teacher  
    template_name = 'firstapp/teacher_detail.html'
    context_object_name = 'teacher'
