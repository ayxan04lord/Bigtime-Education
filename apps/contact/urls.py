from django.urls import path
from . import views

app_name = "contact"

urlpatterns = [
    path("", views.index, name="index"),
    path(
        "submit-application/",
        views.ApplicationSubmitView.as_view(),
        name="submit_application",
    ),
]
