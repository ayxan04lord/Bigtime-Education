from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    # Valyuta konvertoru
    path("valyuta-konvertoru/", views.currency_converter, name="currency_converter"),
    # API endpoints
    path(
        "api/currency/convert/", views.currency_convert_api, name="currency_convert_api"
    ),
    path("api/currency/rates/", views.currency_rates_api, name="currency_rates_api"),
]
