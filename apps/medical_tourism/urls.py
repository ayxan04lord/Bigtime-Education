from django.urls import path
from . import views

app_name = "medical_tourism"

urlpatterns = [
    path("", views.index, name="index"),
    path("xidmetler/", views.services, name="services"),
    path("xidmet/<slug:slug>/", views.service_detail, name="service_detail"),
    path("olkeler/", views.countries, name="countries"),
    path("olke/<slug:slug>/", views.country_detail, name="country_detail"),
    path("xestexana/<slug:slug>/", views.hospital_detail, name="hospital_detail"),
]
