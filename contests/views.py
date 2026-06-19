from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Contest, ContestParticipation
from .forms import ContestForm
from accounts.models import CoachProfile, StudentProfile


def contest_list(request):
    now = timezone.now()
    contests = Contest.objects.filter(is_public=True)
    live = [c for c in contests if c.get_status() == "LIVE"]
    upcoming = [c for c in contests if c.get_status() == "UPCOMING"]
    ended = [c for c in contests if c.get_status() == "ENDED"]
    return render(request, "contests/contest_list.html", {
        "live": live, "upcoming": upcoming, "ended": ended, "now": now,
    })


def contest_detail(request, pk):
    contest = get_object_or_404(Contest, pk=pk)
    participations = ContestParticipation.objects.filter(contest=contest).order_by('-score')
    already_joined = False
    if request.user.is_authenticated and request.user.role == "STUDENT":
        try:
            student = StudentProfile.objects.get(user=request.user)
            already_joined = ContestParticipation.objects.filter(contest=contest, student=student).exists()
        except StudentProfile.DoesNotExist:
            pass
    return render(request, "contests/contest_detail.html", {
        "contest": contest,
        "participations": participations,
        "already_joined": already_joined,
        "status": contest.get_status(),
        "end_timestamp": int(contest.end_time.timestamp() * 1000),
        "start_timestamp": int(contest.start_time.timestamp() * 1000),
    })


@login_required
def join_contest(request, pk):
    contest = get_object_or_404(Contest, pk=pk)
    student = get_object_or_404(StudentProfile, user=request.user)
    if not ContestParticipation.objects.filter(contest=contest, student=student).exists():
        ContestParticipation.objects.create(contest=contest, student=student)
        messages.success(request, f"You joined '{contest.title}'!")
    return redirect("contest_detail", pk=pk)


@login_required
def coach_contests(request):
    coach = get_object_or_404(CoachProfile, user=request.user)
    contests = Contest.objects.filter(coach=coach)
    return render(request, "contests/coach_contests.html", {"contests": contests})


@login_required
def create_contest(request):
    coach = get_object_or_404(CoachProfile, user=request.user)
    form = ContestForm(request.POST or None, coach=coach)
    if form.is_valid():
        contest = form.save(commit=False)
        contest.coach = coach
        contest.save()
        messages.success(request, "Contest created!")
        return redirect("coach_contests")
    return render(request, "contests/contest_form.html", {"form": form, "title": "Create Contest"})


@login_required
def update_contest(request, pk):
    coach = get_object_or_404(CoachProfile, user=request.user)
    contest = get_object_or_404(Contest, pk=pk, coach=coach)
    form = ContestForm(request.POST or None, instance=contest, coach=coach)
    if form.is_valid():
        form.save()
        messages.success(request, "Contest updated!")
        return redirect("coach_contests")
    return render(request, "contests/contest_form.html", {"form": form, "title": "Edit Contest"})


@login_required
def delete_contest(request, pk):
    coach = get_object_or_404(CoachProfile, user=request.user)
    contest = get_object_or_404(Contest, pk=pk, coach=coach)
    if request.method == "POST":
        contest.delete()
        messages.success(request, "Contest deleted.")
        return redirect("coach_contests")
    return render(request, "contests/contest_confirm_delete.html", {"contest": contest})
