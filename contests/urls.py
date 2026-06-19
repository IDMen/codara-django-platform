from django.urls import path
from . import views

urlpatterns = [
    path("contests/", views.contest_list, name="contest_list"),
    path("contests/<int:pk>/", views.contest_detail, name="contest_detail"),
    path("contests/<int:pk>/join/", views.join_contest, name="join_contest"),
    path("coach/contests/", views.coach_contests, name="coach_contests"),
    path("coach/contests/create/", views.create_contest, name="create_contest"),
    path("coach/contests/<int:pk>/edit/", views.update_contest, name="update_contest"),
    path("coach/contests/<int:pk>/delete/", views.delete_contest, name="delete_contest"),
]
