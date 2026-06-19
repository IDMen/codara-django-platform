from django.contrib import admin
from .models import ContestProblemSet, DailyTaskProblemSet

@admin.register(ContestProblemSet)
class ContestProblemSetAdmin(admin.ModelAdmin):
    list_display = ['title', 'coach', 'difficulty', 'is_published', 'created_at']
    list_filter = ['difficulty', 'is_published']
    search_fields = ['title', 'tags']

@admin.register(DailyTaskProblemSet)
class DailyTaskProblemSetAdmin(admin.ModelAdmin):
    list_display = ['title', 'coach', 'difficulty', 'is_published', 'created_at', 'reward_points']
    list_filter = ['difficulty', 'is_published']
    search_fields = ['title', 'tags']
