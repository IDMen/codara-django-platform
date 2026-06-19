from django.urls import path
from . import views

urlpatterns = [
    path("problems/", views.problemset_list, name="problemset_list"),
    path("problems/contest/<int:pk>/", views.contest_problemset_detail, name="contest_problemset_detail"),
    path("problems/daily/<int:pk>/", views.daily_task_detail, name="daily_task_detail"),
    path("coach/problemsets/", views.coach_problemsets, name="coach_problemsets"),
    path("coach/problemsets/contest/create/", views.create_contest_problemset, name="create_contest_problemset"),
    path("coach/problemsets/contest/<int:pk>/edit/", views.update_contest_problemset, name="update_contest_problemset"),
    path("coach/problemsets/contest/<int:pk>/delete/", views.delete_contest_problemset, name="delete_contest_problemset"),
    path("coach/problemsets/daily/create/", views.create_daily_task, name="create_daily_task"),
    path("coach/problemsets/daily/<int:pk>/edit/", views.update_daily_task, name="update_daily_task"),
    path("coach/problemsets/daily/<int:pk>/delete/", views.delete_daily_task, name="delete_daily_task"),
]
