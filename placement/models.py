from django.db import models
from accounts.models import StudentProfile


class PlacementQuestion(models.Model):
    class Topic(models.TextChoices):
        ARRAYS = "ARRAYS", "Arrays"
        STRINGS = "STRINGS", "Strings"
        DP = "DP", "Dynamic Programming"
        GRAPHS = "GRAPHS", "Graphs"
        MATH = "MATH", "Mathematics"
        SORTING = "SORTING", "Sorting"
        TREES = "TREES", "Trees"
        GREEDY = "GREEDY", "Greedy"

    question = models.TextField()
    option_a = models.CharField(max_length=300)
    option_b = models.CharField(max_length=300)
    option_c = models.CharField(max_length=300)
    option_d = models.CharField(max_length=300)
    correct_answer = models.CharField(max_length=1, choices=[('A','A'),('B','B'),('C','C'),('D','D')])
    topic = models.CharField(max_length=20, choices=Topic.choices, default=Topic.ARRAYS)
    explanation = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Q{self.order}: {self.question[:60]}"


class PlacementResult(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='placement_results')
    score = models.PositiveIntegerField(default=0)
    total = models.PositiveIntegerField(default=20)
    level_assigned = models.CharField(max_length=20)
    taken_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-taken_at"]

    def __str__(self):
        return f"{self.student} — {self.score}/{self.total} → {self.level_assigned}"

    def percentage(self):
        return round((self.score / self.total) * 100) if self.total > 0 else 0
