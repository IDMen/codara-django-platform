from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Badge, StudentBadge, RewardItem, RewardRedemption, StudentInventory
from accounts.models import StudentProfile


def rewards_store(request):
    badges = Badge.objects.all()
    
    clothing_items = RewardItem.objects.filter(is_available=True, category=RewardItem.Category.CLOTHING)
    accessory_items = RewardItem.objects.filter(is_available=True, category=RewardItem.Category.ACCESSORIES)
    digital_items = RewardItem.objects.filter(is_available=True, category=RewardItem.Category.DIGITAL)
    
    earned_badges = []
    owned_items = []
    student = None
    if request.user.is_authenticated and request.user.role == "STUDENT":
        try:
            student = StudentProfile.objects.get(user=request.user)
            earned_badges = list(StudentBadge.objects.filter(student=student).values_list('badge_id', flat=True))
            owned_items = list(StudentInventory.objects.filter(student=student).values_list('item_id', flat=True))
        except StudentProfile.DoesNotExist:
            pass
            
    return render(request, "rewards/rewards_store.html", {
        "badges": badges, 
        "clothing_items": clothing_items,
        "accessory_items": accessory_items,
        "digital_items": digital_items,
        "earned_badges": earned_badges, 
        "owned_items": owned_items,
        "student": student,
    })


@login_required
def buy_item(request, item_id):
    if request.user.role != "STUDENT":
        messages.error(request, "Only students can buy items from the store.")
        return redirect("rewards_store")
        
    student = get_object_or_404(StudentProfile, user=request.user)
    item = get_object_or_404(RewardItem, id=item_id, is_available=True)
    
    if student.points >= item.points_cost:
        # Check stock for physical items
        if item.category in [RewardItem.Category.CLOTHING, RewardItem.Category.ACCESSORIES]:
            if item.stock <= 0:
                messages.error(request, f"Sorry, '{item.name}' is out of stock.")
                return redirect("rewards_store")
        
        # Deduct points
        student.points -= item.points_cost
        student.save()
        
        # Decrease stock if physical
        if item.category in [RewardItem.Category.CLOTHING, RewardItem.Category.ACCESSORIES]:
            item.stock -= 1
            if item.stock == 0:
                item.is_available = False
            item.save()
            
        # Add to inventory
        StudentInventory.objects.create(student=student, item=item)
        messages.success(request, f"🎉 You successfully purchased '{item.name}'!")
    else:
        messages.error(request, f"Not enough points. You need {item.points_cost} pts.")
    return redirect("rewards_store")


@login_required
def my_inventory(request):
    if request.user.role != "STUDENT":
        return redirect("coach_dashboard")
    student = get_object_or_404(StudentProfile, user=request.user)
    inventory = StudentInventory.objects.filter(student=student).order_by('-acquired_at')
    
    return render(request, "rewards/my_inventory.html", {
        "inventory": inventory,
        "student": student
    })


@login_required
def daily_checkin(request):
    from django.utils import timezone
    from accounts.models import DailyActivity
    student = get_object_or_404(StudentProfile, user=request.user)
    today = timezone.now().date()
    activity, created = DailyActivity.objects.get_or_create(
        student=student, date=today,
        defaults={"points_earned": 10}
    )
    if created:
        student.add_points(10)
        student.streak += 1
        student.save()
        messages.success(request, "🔥 Daily check-in! +10 points. Streak: " + str(student.streak))
    else:
        messages.info(request, "Already checked in today!")
    return redirect("student_dashboard")
