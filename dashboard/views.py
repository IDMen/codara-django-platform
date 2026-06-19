from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
import json
from accounts.models import CoachProfile, StudentProfile, CoachingRequest, DailyActivity
from problems.models import ContestProblemSet, DailyTaskProblemSet
from contests.models import Contest, ContestParticipation
from rewards.models import StudentBadge, RewardRedemption


@login_required
def student_dashboard(request):
    if request.user.role != "STUDENT":
        return redirect("coach_dashboard")

    try:
        student = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        student = StudentProfile.objects.create(user=request.user)

    # Coaching info
    accepted = CoachingRequest.objects.filter(student=student, status="ACCEPTED")
    my_coaches = [r.coach for r in accepted]

    # Problem sets from accepted coaches
    problemsets = ContestProblemSet.objects.filter(coach__in=my_coaches, is_published=True)[:5]

    # Upcoming contests
    now = timezone.now()
    contests = Contest.objects.filter(is_public=True, end_time__gte=now)[:3]

    # Daily activity — last 53 weeks (GitHub-style)
    today = timezone.now().date()
    start_date = today - timedelta(weeks=52)
    activities = DailyActivity.objects.filter(student=student, date__gte=start_date)
    activity_map = {str(a.date): a.problems_solved for a in activities}

    # Build calendar data
    calendar_days = []
    d = start_date
    while d <= today:
        solved = activity_map.get(str(d), 0)
        lvl = 0 if solved == 0 else (1 if solved < 2 else (2 if solved < 4 else (3 if solved < 7 else 4)))
        calendar_days.append({"date": str(d), "level": lvl, "solved": solved})
        d += timedelta(days=1)

    # Badges
    badges = StudentBadge.objects.filter(student=student).select_related("badge")[:6]

    # All coach requests
    all_requests = CoachingRequest.objects.filter(student=student)
    coach_requests_map = {r.coach_id: r.status for r in all_requests}

    return render(request, "dashboard/student_dashboard.html", {
        "student": student,
        "my_coaches": my_coaches,
        "problemsets": problemsets,
        "contests": contests,
        "calendar_days": json.dumps(calendar_days),
        "badges": badges,
        "coach_requests_map": coach_requests_map,
    })


@login_required
def coach_dashboard(request):
    if request.user.role != "COACH":
        return redirect("student_dashboard")

    try:
        coach = CoachProfile.objects.get(user=request.user)
    except CoachProfile.DoesNotExist:
        coach = CoachProfile.objects.create(user=request.user)

    accepted = CoachingRequest.objects.filter(coach=coach, status="ACCEPTED")
    pending = CoachingRequest.objects.filter(coach=coach, status="PENDING")
    students_count = accepted.count()
    monthly_revenue = students_count * coach.price_per_month

    problemsets = ContestProblemSet.objects.filter(coach=coach)
    contests = Contest.objects.filter(coach=coach)

    # Recent students
    recent_students = [r.student for r in accepted[:5]]

    return render(request, "dashboard/coach_dashboard.html", {
        "coach": coach,
        "students_count": students_count,
        "monthly_revenue": monthly_revenue,
        "pending_requests": pending,
        "pending_count": pending.count(),
        "accepted_requests": accepted,
        "recent_students": recent_students,
        "problemsets_count": problemsets.count(),
        "contests_count": contests.count(),
        "problemsets": problemsets[:5],
        "contests": contests[:5],
    })
