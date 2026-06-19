from django.db import models
from accounts.models import StudentProfile


class Badge(models.Model):
    class BadgeType(models.TextChoices):
        STREAK = "STREAK", "Streak"
        SOLVER = "SOLVER", "Solver"
        CONTEST = "CONTEST", "Contest"
        SPECIAL = "SPECIAL", "Special"

    name = models.CharField(max_length=100)
    description = models.CharField(max_length=300)
    icon = models.CharField(max_length=10, default="🏆")
    badge_type = models.CharField(max_length=20, choices=BadgeType.choices, default=BadgeType.SPECIAL)
    points_required = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name


class StudentBadge(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='earned_badges')
    badge = models.ForeignKey(Badge, on_delete=models.CASCADE)
    earned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("student", "badge")

    def __str__(self):
        return f"{self.student} — {self.badge.name}"


class RewardItem(models.Model):
    class Category(models.TextChoices):
        CLOTHING = "CLOTHING", "Clothing"
        ACCESSORIES = "ACCESSORIES", "Accessories"
        DIGITAL = "DIGITAL", "Digital Rewards"

    name = models.CharField(max_length=100)
    description = models.CharField(max_length=300)
    category = models.CharField(max_length=20, choices=Category.choices, default=Category.DIGITAL)
    icon = models.CharField(max_length=10, default="🎁", help_text="Emoji icon if no image")
    image = models.ImageField(upload_to="store_items/", blank=True, null=True)
    points_cost = models.PositiveIntegerField(default=100)
    is_available = models.BooleanField(default=True)
    stock = models.PositiveIntegerField(default=999)

    def __str__(self):
        return f"[{self.get_category_display()}] {self.name}"


class RewardRedemption(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='redemptions')
    item = models.ForeignKey(RewardItem, on_delete=models.CASCADE)
    redeemed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} redeemed {self.item.name}"

class StudentInventory(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='inventory')
    item = models.ForeignKey(RewardItem, on_delete=models.CASCADE)
    acquired_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} owns {self.item.name}"
