from django.shortcuts import render, redirect
from django.contrib import messages
from accounts.models import CoachProfile, StudentProfile
from contests.models import Contest
from problems.models import ContestProblemSet, DailyTaskProblemSet
from django.utils import timezone


def landing(request):
    if request.user.is_authenticated:
        # Superusers without a role go to admin
        if request.user.is_superuser and not request.user.role:
            return redirect("/admin/")
        if request.user.role == "COACH":
            return redirect("coach_dashboard")
        return redirect("student_dashboard")
    coaches = CoachProfile.objects.all()[:4]
    contests = Contest.objects.filter(is_public=True)[:3]
    stats = {
        "students": StudentProfile.objects.count(),
        "coaches": CoachProfile.objects.count(),
        "problemsets": ContestProblemSet.objects.filter(is_published=True).count() + DailyTaskProblemSet.objects.filter(is_published=True).count(),
        "contests": Contest.objects.count(),
    }
    return render(request, "core/landing.html", {
        "coaches": coaches, "contests": contests, "stats": stats,
    })


def about(request):
    return render(request, "core/about.html")


def contact(request):
    if request.method == "POST":
        messages.success(request, "Message sent! We'll get back to you soon.")
        return redirect("contact")
    return render(request, "core/contact.html")


def pricing(request):
    coaches = CoachProfile.objects.filter(is_available=True).order_by("price_per_month")[:6]
    return render(request, "core/pricing.html", {"coaches": coaches})
