from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'important', 'created', 'datecompleted')
    list_filter = ('important', 'datecompleted', 'created')
    search_fields = ('title', 'description', 'user__username')
    list_select_related = ('user',)
    ordering = ('datecompleted', '-created')
    date_hierarchy = 'created'
