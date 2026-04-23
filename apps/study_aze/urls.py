from django.urls import path
from . import views

app_name = "study_aze"

urlpatterns = [
    path("universitetler/", views.universities, name="universities"),
    path("yenilikler/", views.innovations, name="innovations"),
    path("yenilikler/<str:slug>/", views.blog_detail, name="blog_detail"),
    path(
        "test-multilingual/", views.test_multilingual, name="test_multilingual"
    ),  # Test üçün
]
