from django.db import models
from django.urls import reverse

# Create your models here.
class Faculty(models.Model):  
    #описание факультета
    name = models.CharField(max_length=200, help_text="Введите наименование факультета")
    def __str__(self):
        return self.name

class Course(models.Model):   
    #описание учебного курса
    title = models.CharField(max_length=200)
    teachers = models.ForeignKey('Teacher', on_delete=models.SET_NULL, null=True)  #
    summary = models.TextField(max_length=1000, help_text="Введите описание учебного курса")
    faculty = models.ManyToManyField('Faculty', help_text="Выберите факультет")  
    def __str__(self):
        return self.title
    def get_absolute_url(self):
       return reverse('firstapp:course-detail', args=[str(self.pk)])
    def display_faculty(self):  
        """
        Вывод строки в списке курсов. Для показа факультетов в Admin-панели.
        """
        return ', '.join([faculty.name for faculty in self.faculty.all()[:3]])
    display_faculty.short_description = 'Faculty'

class Teacher(models.Model):
    #данные о преподавателе
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField(null=True, blank=True)

    def get_absolute_url(self):
        return reverse('firstapp:teacher-detail', args=[str(self.id)])

    def __str__(self):
     return '%s, %s' % (self.last_name, self.first_name)
