from django.urls import path
from . import views

app_name = "alx_partnerships"

urlpatterns = [
    path("", views.apply, name="apply"),
    path("submitted/", views.thanks, name="thanks"),
]
