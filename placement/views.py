from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import PlacementQuestion, PlacementResult
from accounts.models import StudentProfile


@login_required
def placement_test(request):
    student = get_object_or_404(StudentProfile, user=request.user)
    questions = list(PlacementQuestion.objects.all()[:20])
    if not questions:
        messages.error(request, "No placement questions available yet.")
        return redirect("student_dashboard")

    if request.method == "POST":
        score = 0
        for q in questions:
            answer = request.POST.get(f"q_{q.id}", "")
            if answer.upper() == q.correct_answer.upper():
                score += 1

        if score >= 19:
            level = "ADVANCED"
        elif score >= 15:
            level = "LEVEL3"
        elif score >= 10:
            level = "LEVEL2"
        elif score >= 5:
            level = "LEVEL1"
        else:
            level = "BEGINNER"

        PlacementResult.objects.create(
            student=student, score=score,
            total=len(questions), level_assigned=level
        )
        student.level = level
        student.placement_done = True
        student.save()
        return redirect("placement_result")

    return render(request, "placement/placement_test.html", {
        "questions": questions,
        "total": len(questions),
    })


@login_required
def placement_result(request):
    student = get_object_or_404(StudentProfile, user=request.user)
    result = PlacementResult.objects.filter(student=student).first()
    return render(request, "placement/placement_result.html", {
        "result": result, "student": student,
    })
