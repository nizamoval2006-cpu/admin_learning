from django.contrib import admin
from .models import Teacher, Faculty, Course  


# admin.site.register(course)
class CourseAdmin(admin.ModelAdmin):  
    list_display = ('title', 'teachers', 'display_faculty')


# Register the admin class with the associated model
admin.site.register(Course, CourseAdmin)


# admin.site.register(teacher)
# define the admin class
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'date_of_birth')


# Register the admin class with the associated model
admin.site.register(Teacher, TeacherAdmin)


admin.site.register(Faculty)
# Register your models here.