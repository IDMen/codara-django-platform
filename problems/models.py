from django.db import models
from accounts.models import CoachProfile, StudentProfile


class BaseProblemSet(models.Model):
    coach = models.ForeignKey(CoachProfile, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    class Difficulty(models.TextChoices):
        EASY = "EASY", "Easy"
        MEDIUM = "MEDIUM", "Medium"
        HARD = "HARD", "Hard"
        EXPERT = "EXPERT", "Expert"

    difficulty = models.CharField(max_length=10, choices=Difficulty.choices, default=Difficulty.MEDIUM)
    tags = models.CharField(max_length=300, blank=True, help_text="Comma-separated tags e.g. DP, Graphs, Trees")
    problems_links = models.TextField(help_text="One Codeforces/LeetCode link per line", blank=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

    def __str__(self):
        return self.title

    def get_tags_list(self):
        return [t.strip() for t in self.tags.split(",") if t.strip()]

    def get_problems_list(self):
        return [p.strip() for p in self.problems_links.splitlines() if p.strip()]

    def problems_count(self):
        return len(self.get_problems_list())


class ContestProblemSet(BaseProblemSet):
    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contest Problem Set"

    # Make related_name unique
    coach = models.ForeignKey(CoachProfile, on_delete=models.CASCADE, related_name='contest_problemsets')


class DailyTaskProblemSet(BaseProblemSet):
    reward_points = models.PositiveIntegerField(default=50, help_text="Points awarded for completing this task")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Daily Task Problem Set"

    coach = models.ForeignKey(CoachProfile, on_delete=models.CASCADE, related_name='daily_task_problemsets')
