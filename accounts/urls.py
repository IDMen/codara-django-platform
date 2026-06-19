from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.CustomLoginView.as_view(), name="login"),
    path("logout/", views.custom_logout, name="logout"),
    path("register/", views.register_select, name="register_select"),
    path("register/coach/", views.register_coach, name="register_coach"),
    path("register/student/", views.register_student, name="register_student"),
    path("profile/", views.profile_view, name="profile"),
    path("coaches/", views.coaches_list, name="coaches_list"),
    path("coaches/<int:coach_id>/", views.coach_detail, name="coach_detail"),
    path("coaches/<int:coach_id>/request/", views.request_coach, name="request_coach"),
    path("request/<int:request_id>/accept/", views.accept_request, name="accept_request"),
    path("request/<int:request_id>/reject/", views.reject_request, name="reject_request"),
]
