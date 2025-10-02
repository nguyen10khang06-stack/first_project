from django.urls import path
from first_app import views

urlpatterns = [
    path("tv/", views.tv, name="tv"),
    path("laptop/", views.laptop, name="laptop"),
    path("kitchen/", views.kitchen, name="kitchen"),
]