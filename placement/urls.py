from django.urls import path
from . import views

urlpatterns = [
    path("placement/", views.placement_test, name="placement_test"),
    path("placement/result/", views.placement_result, name="placement_result"),
]
