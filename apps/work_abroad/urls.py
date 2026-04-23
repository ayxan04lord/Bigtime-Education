from django.urls import path
from . import views

app_name = "work_abroad"

urlpatterns = [
    path("", views.index, name="index"),
    path("<slug:country_slug>/", views.country_detail, name="country_detail"),
]
