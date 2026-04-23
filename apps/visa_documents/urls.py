from django.urls import path
from . import views

app_name = "visa_documents"

urlpatterns = [
    # Viza ana səhifəsi
    path("", views.visa_list, name="index"),
    # Ölkəyə görə viza məlumatları
    path("<slug:country_slug>/", views.visa_detail, name="detail"),
]
