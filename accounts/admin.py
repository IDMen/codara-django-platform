from django.contrib import admin
from .models import User, CoachProfile, StudentProfile, CoachingRequest, DailyActivity

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['email', 'first_name', 'last_name', 'role', 'is_active']
    list_filter = ['role', 'is_active']
    search_fields = ['email', 'first_name', 'last_name']

@admin.register(CoachProfile)
class CoachProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'expertise', 'price_per_month', 'rating', 'is_available']
    list_filter = ['is_available']

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'level', 'points', 'streak', 'total_solved']
    list_filter = ['level']

@admin.register(CoachingRequest)
class CoachingRequestAdmin(admin.ModelAdmin):
    list_display = ['student', 'coach', 'status', 'created_at']
    list_filter = ['status']

@admin.register(DailyActivity)
class DailyActivityAdmin(admin.ModelAdmin):
    list_display = ['student', 'date', 'problems_solved', 'points_earned']