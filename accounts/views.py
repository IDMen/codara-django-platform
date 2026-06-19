from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from .forms import (
    CoachRegisterForm, StudentRegisterForm,
    UserUpdateForm, CoachProfileUpdateForm, StudentProfileUpdateForm
)
from .models import CoachProfile, StudentProfile, CoachingRequest, DailyActivity


class CustomLoginView(LoginView):
    template_name = "accounts/login.html"

    def get_success_url(self):
        user = self.request.user
        if user.role == "COACH":
            return reverse_lazy("coach_dashboard")
        return reverse_lazy("student_dashboard")


def register_select(request):
    return render(request, "accounts/register_select.html")


def register_coach(request):
    if request.method == "POST":
        form = CoachRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = "COACH"
            user.first_name = form.cleaned_data.get("first_name", "")
            user.last_name = form.cleaned_data.get("last_name", "")
            user.save()
            CoachProfile.objects.create(
                user=user,
                phone_number=form.cleaned_data.get("phone_number", ""),
                years_of_experience=form.cleaned_data.get("years_of_experience", 0),
                top_rank=form.cleaned_data.get("top_rank", ""),
                price_per_month=form.cleaned_data.get("price_per_month", 0),
                linkedin_link=form.cleaned_data.get("linkedin_link", ""),
                codeforces_link=form.cleaned_data.get("codeforces_link", ""),
                description=form.cleaned_data.get("description", ""),
            )
            messages.success(request, "Coach account created! Please log in.")
            return redirect("login")
    else:
        form = CoachRegisterForm()
    return render(request, "accounts/register_coach.html", {"form": form})


def register_student(request):
    if request.method == "POST":
        form = StudentRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = "STUDENT"
            user.first_name = form.cleaned_data.get("first_name", "")
            user.last_name = form.cleaned_data.get("last_name", "")
            user.save()
            StudentProfile.objects.create(
                user=user,
                phone_number=form.cleaned_data.get("phone_number", ""),
                university=form.cleaned_data.get("university", ""),
            )
            messages.success(request, "Student account created! Please log in.")
            return redirect("login")
    else:
        form = StudentRegisterForm()
    return render(request, "accounts/register_student.html", {"form": form})


@login_required
def profile_view(request):
    profile = None
    coach_form = None
    student_form = None
    user_form = UserUpdateForm(instance=request.user)

    if request.user.role == "COACH":
        try:
            profile = CoachProfile.objects.get(user=request.user)
        except CoachProfile.DoesNotExist:
            profile = CoachProfile.objects.create(user=request.user)
        coach_form = CoachProfileUpdateForm(instance=profile)
    else:
        try:
            profile = StudentProfile.objects.get(user=request.user)
        except StudentProfile.DoesNotExist:
            profile = StudentProfile.objects.create(user=request.user)
        student_form = StudentProfileUpdateForm(instance=profile)

    if request.method == "POST":
        user_form = UserUpdateForm(request.POST, instance=request.user)
        if request.user.role == "COACH":
            coach_form = CoachProfileUpdateForm(request.POST, request.FILES, instance=profile)
            if user_form.is_valid() and coach_form.is_valid():
                user_form.save()
                coach_form.save()
                messages.success(request, "Profile updated successfully!")
                return redirect("profile")
        else:
            student_form = StudentProfileUpdateForm(request.POST, request.FILES, instance=profile)
            if user_form.is_valid() and student_form.is_valid():
                user_form.save()
                student_form.save()
                messages.success(request, "Profile updated successfully!")
                return redirect("profile")

    return render(request, "accounts/profile.html", {
        "user_form": user_form,
        "coach_form": coach_form,
        "student_form": student_form,
        "profile": profile,
    })


def coaches_list(request):
    coaches = CoachProfile.objects.all().order_by("-rating")
    return render(request, "accounts/coaches_list.html", {"coaches": coaches})


def coach_detail(request, coach_id):
    coach = get_object_or_404(CoachProfile, id=coach_id)
    student = None
    request_status = None
    if request.user.is_authenticated and request.user.role == "STUDENT":
        try:
            student = StudentProfile.objects.get(user=request.user)
            req = CoachingRequest.objects.filter(student=student, coach=coach).first()
            request_status = req.status if req else None
        except StudentProfile.DoesNotExist:
            pass
    return render(request, "accounts/coach_detail.html", {
        "coach": coach,
        "request_status": request_status,
    })


@login_required
def accept_request(request, request_id):
    coach_profile = get_object_or_404(CoachProfile, user=request.user)
    coaching_request = get_object_or_404(CoachingRequest, id=request_id, coach=coach_profile)
    coaching_request.status = "ACCEPTED"
    coaching_request.save()
    messages.success(request, "Request accepted!")
    return redirect("coach_dashboard")


@login_required
def reject_request(request, request_id):
    coach_profile = get_object_or_404(CoachProfile, user=request.user)
    coaching_request = get_object_or_404(CoachingRequest, id=request_id, coach=coach_profile)
    coaching_request.status = "REJECTED"
    coaching_request.save()
    messages.info(request, "Request rejected.")
    return redirect("coach_dashboard")


@login_required
def request_coach(request, coach_id):
    coach = get_object_or_404(CoachProfile, id=coach_id)
    student = get_object_or_404(StudentProfile, user=request.user)
    existing = CoachingRequest.objects.filter(coach=coach, student=student).first()
    if existing:
        if existing.status == "REJECTED":
            existing.status = "PENDING"
            existing.save()
            messages.success(request, "Request re-sent!")
    else:
        CoachingRequest.objects.create(coach=coach, student=student, status="PENDING")
        messages.success(request, f"Request sent to {coach.user.get_full_name()}!")
    return redirect("coaches_list")

def custom_logout(request):
    logout(request)
    return redirect("landing")