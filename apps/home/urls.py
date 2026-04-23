from django.urls import path
from . import views

app_name = "home"

urlpatterns = [
    path("", views.index, name="index"),
    path("haqqimizda/", views.about, name="about"),
    path("faq/", views.faq, name="faq"),
    path("partnyorlar/", views.partners, name="partners"),
    path("qalereya/", views.gallery, name="gallery"),
    path("poll/vote/", views.poll_vote, name="poll_vote"),
]
