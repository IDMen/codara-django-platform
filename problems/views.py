from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import ContestProblemSet, DailyTaskProblemSet
from .forms import ContestProblemSetForm, DailyTaskProblemSetForm
from accounts.models import CoachProfile, StudentProfile, CoachingRequest

def problemset_list(request):
    difficulty = request.GET.get('difficulty', '')
    tag = request.GET.get('tag', '')
    
    contest_ps = ContestProblemSet.objects.filter(is_published=True)
    daily_ps = DailyTaskProblemSet.objects.filter(is_published=True)
    
    if difficulty:
        contest_ps = contest_ps.filter(difficulty=difficulty)
        daily_ps = daily_ps.filter(difficulty=difficulty)
    if tag:
        contest_ps = contest_ps.filter(tags__icontains=tag)
        daily_ps = daily_ps.filter(tags__icontains=tag)
        
    # We will pass authorized coach IDs to the template so it can show lock icons
    authorized_coach_ids = []
    if request.user.is_authenticated and request.user.role == "STUDENT":
        try:
            student = request.user.student_profile
            authorized_coach_ids = list(CoachingRequest.objects.filter(student=student, status="ACCEPTED").values_list('coach_id', flat=True))
        except StudentProfile.DoesNotExist:
            pass

    return render(request, "problems/problemset_list.html", {
        "contest_ps": contest_ps,
        "daily_ps": daily_ps,
        "difficulty": difficulty,
        "tag": tag,
        "authorized_coach_ids": authorized_coach_ids,
    })

def check_ps_access(request, ps):
    if request.user.is_superuser:
        return True
    if request.user.role == "COACH":
        return True
    if request.user.role == "STUDENT":
        try:
            student = request.user.student_profile
            return CoachingRequest.objects.filter(student=student, coach=ps.coach, status="ACCEPTED").exists()
        except StudentProfile.DoesNotExist:
            return False
    return False

@login_required
def contest_problemset_detail(request, pk):
    ps = get_object_or_404(ContestProblemSet, pk=pk, is_published=True)
    if not check_ps_access(request, ps):
        messages.error(request, "Access Denied: You must be a student of this coach to view this problem set.")
        return redirect("problemset_list")
    return render(request, "problems/problemset_detail.html", {"ps": ps, "type": "Contest"})

@login_required
def daily_task_detail(request, pk):
    ps = get_object_or_404(DailyTaskProblemSet, pk=pk, is_published=True)
    if not check_ps_access(request, ps):
        messages.error(request, "Access Denied: You must be a student of this coach to view this daily task.")
        return redirect("problemset_list")
    return render(request, "problems/problemset_detail.html", {"ps": ps, "type": "Daily Task"})

@login_required
def coach_problemsets(request):
    coach = get_object_or_404(CoachProfile, user=request.user)
    contest_ps = ContestProblemSet.objects.filter(coach=coach)
    daily_ps = DailyTaskProblemSet.objects.filter(coach=coach)
    return render(request, "problems/coach_problemsets.html", {
        "contest_ps": contest_ps,
        "daily_ps": daily_ps
    })

@login_required
def create_contest_problemset(request):
    coach = get_object_or_404(CoachProfile, user=request.user)
    form = ContestProblemSetForm(request.POST or None)
    if form.is_valid():
        ps = form.save(commit=False)
        ps.coach = coach
        ps.save()
        messages.success(request, "Contest Problem set created!")
        return redirect("coach_problemsets")
    return render(request, "problems/problemset_form.html", {"form": form, "title": "Create Contest Problem Set"})

@login_required
def update_contest_problemset(request, pk):
    coach = get_object_or_404(CoachProfile, user=request.user)
    ps = get_object_or_404(ContestProblemSet, pk=pk, coach=coach)
    form = ContestProblemSetForm(request.POST or None, instance=ps)
    if form.is_valid():
        form.save()
        messages.success(request, "Contest Problem set updated!")
        return redirect("coach_problemsets")
    return render(request, "problems/problemset_form.html", {"form": form, "title": "Edit Contest Problem Set"})

@login_required
def delete_contest_problemset(request, pk):
    coach = get_object_or_404(CoachProfile, user=request.user)
    ps = get_object_or_404(ContestProblemSet, pk=pk, coach=coach)
    if request.method == "POST":
        ps.delete()
        messages.success(request, "Problem set deleted.")
        return redirect("coach_problemsets")
    return render(request, "problems/problemset_confirm_delete.html", {"ps": ps})

@login_required
def create_daily_task(request):
    coach = get_object_or_404(CoachProfile, user=request.user)
    form = DailyTaskProblemSetForm(request.POST or None)
    if form.is_valid():
        ps = form.save(commit=False)
        ps.coach = coach
        ps.save()
        messages.success(request, "Daily Task Problem set created!")
        return redirect("coach_problemsets")
    return render(request, "problems/problemset_form.html", {"form": form, "title": "Create Daily Task"})

@login_required
def update_daily_task(request, pk):
    coach = get_object_or_404(CoachProfile, user=request.user)
    ps = get_object_or_404(DailyTaskProblemSet, pk=pk, coach=coach)
    form = DailyTaskProblemSetForm(request.POST or None, instance=ps)
    if form.is_valid():
        form.save()
        messages.success(request, "Daily Task updated!")
        return redirect("coach_problemsets")
    return render(request, "problems/problemset_form.html", {"form": form, "title": "Edit Daily Task"})

@login_required
def delete_daily_task(request, pk):
    coach = get_object_or_404(CoachProfile, user=request.user)
    ps = get_object_or_404(DailyTaskProblemSet, pk=pk, coach=coach)
    if request.method == "POST":
        ps.delete()
        messages.success(request, "Daily Task deleted.")
        return redirect("coach_problemsets")
    return render(request, "problems/problemset_confirm_delete.html", {"ps": ps})
