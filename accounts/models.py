from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.conf import settings
from django.utils import timezone


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)

    objects = CustomUserManager()

    class Role(models.TextChoices):
        STUDENT = "STUDENT", "Student"
        COACH = "COACH", "Coach"

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.STUDENT)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.email


class CoachProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='coach_profile')
    profile_photo = models.ImageField(upload_to="coach_photos/", blank=True, null=True)
    bio = models.TextField(blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    years_of_experience = models.PositiveIntegerField(default=0)
    top_rank = models.CharField(max_length=100, blank=True)
    expertise = models.CharField(max_length=200, blank=True, help_text="e.g. DP, Graphs, ICPC")
    university = models.CharField(max_length=200, blank=True)
    price_per_month = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=5.0)
    linkedin_link = models.URLField(blank=True)
    codeforces_link = models.URLField(blank=True)
    github_link = models.URLField(blank=True)
    description = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Coach: {self.user.get_full_name()}"

    def get_students_count(self):
        return CoachingRequest.objects.filter(coach=self, status="ACCEPTED").count()


class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    profile_photo = models.ImageField(upload_to="student_photos/", blank=True, null=True)
    bio = models.TextField(blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    university = models.CharField(max_length=200, blank=True)
    github_username = models.CharField(max_length=100, blank=True)
    linkedin_url = models.URLField(blank=True)
    codeforces_username = models.CharField(max_length=100, blank=True)
    leetcode_username = models.CharField(max_length=100, blank=True)
    atcoder_username = models.CharField(max_length=100, blank=True)
    codechef_username = models.CharField(max_length=100, blank=True)

    class Level(models.TextChoices):
        BEGINNER = "BEGINNER", "Beginner"
        LEVEL1 = "LEVEL1", "Level 1"
        LEVEL2 = "LEVEL2", "Level 2"
        LEVEL3 = "LEVEL3", "Level 3"
        ADVANCED = "ADVANCED", "Advanced"

    level = models.CharField(max_length=20, choices=Level.choices, default=Level.BEGINNER)
    points = models.PositiveIntegerField(default=0)
    streak = models.PositiveIntegerField(default=0)
    total_solved = models.PositiveIntegerField(default=0)
    placement_done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Student: {self.user.get_full_name()}"

    def add_points(self, pts):
        self.points += pts
        self.save()


class CoachingRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        ACCEPTED = "ACCEPTED", "Accepted"
        REJECTED = "REJECTED", "Rejected"

    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='coaching_requests')
    coach = models.ForeignKey(CoachProfile, on_delete=models.CASCADE, related_name='coaching_requests')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("student", "coach")

    def __str__(self):
        return f"{self.student} → {self.coach} [{self.status}]"


class DailyActivity(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='daily_activities')
    date = models.DateField(default=timezone.now)
    problems_solved = models.PositiveIntegerField(default=0)
    points_earned = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ("student", "date")
        ordering = ["-date"]

    def __str__(self):
        return f"{self.student.user.email} — {self.date}"
