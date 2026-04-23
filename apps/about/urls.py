from django.urls import path, re_path
from . import views

app_name = "about"

urlpatterns = [
    path("anonslar/", views.announcements, name="announcements"),
    re_path(
        r"^anonslar/(?P<slug>[-\w]+)/$",
        views.announcement_detail,
        name="announcement_detail",
    ),
    path("reyler/", views.testimonials_list, name="testimonials"),
]
