from django.urls import path
from . import views

urlpatterns = [
    path("rewards/", views.rewards_store, name="rewards_store"),
    path("rewards/buy/<int:item_id>/", views.buy_item, name="buy_item"),
    path("rewards/inventory/", views.my_inventory, name="my_inventory"),
    path("rewards/checkin/", views.daily_checkin, name="daily_checkin"),
]
