from django.contrib import admin
from .models import Classroom, Student, StudentLog

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'marks', 'age', 'classroom')
    search_fields = ('name',)
    list_filter = ('classroom',)

class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('name',)

class StudentLogAdmin(admin.ModelAdmin):
    list_display = ('student', 'action')

admin.site.register(Student, StudentAdmin)
admin.site.register(Classroom, ClassroomAdmin)
admin.site.register(StudentLog, StudentLogAdmin)