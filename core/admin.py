from django.contrib import admin
from .models import Classroom, StudentGroup, Schedule, Subject

admin.site.register(Classroom)
admin.site.register(StudentGroup)
admin.site.register(Subject) # <-- Добавили

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('day', 'start_time', 'group', 'subject', 'classroom')
    list_filter = ('day', 'classroom', 'group')