from django.db import models
from django.utils import timezone
from accounts.models import CoachProfile, StudentProfile
from problems.models import ContestProblemSet

class Contest(models.Model):
    class Status(models.TextChoices):
        UPCOMING = "UPCOMING", "Upcoming"
        LIVE = "LIVE", "Live"
        ENDED = "ENDED", "Ended"

    coach = models.ForeignKey(CoachProfile, on_delete=models.CASCADE, related_name='contests')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    problemset = models.ForeignKey(ContestProblemSet, on_delete=models.SET_NULL, null=True, blank=True)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-start_time"]

    def __str__(self):
        return self.title

    def get_status(self):
        now = timezone.now()
        if now < self.start_time:
            return "UPCOMING"
        elif now > self.end_time:
            return "ENDED"
        return "LIVE"

    def duration_minutes(self):
        return int((self.end_time - self.start_time).total_seconds() // 60)


class ContestParticipation(models.Model):
    contest = models.ForeignKey(Contest, on_delete=models.CASCADE, related_name='participations')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='contest_participations')
    score = models.PositiveIntegerField(default=0)
    rank = models.PositiveIntegerField(null=True, blank=True)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("contest", "student")
        ordering = ["-score"]

    def __str__(self):
        return f"{self.student} in {self.contest}"
