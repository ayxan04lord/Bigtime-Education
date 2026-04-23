from django.urls import path
from . import views

app_name = "international_education"

urlpatterns = [
    # Ana səhifə
    # Ausbildung səhifələri (əvvələ köçürülüb)
    # path("ausbildung/almaniya/", views.ausbildung_germany, name="ausbildung_germany"),
    path(
        "ausbildung/proqramlar/", views.ausbildung_programs, name="ausbildung_programs"
    ),
    # Ölkə səhifəsi (dövlət/özəl seçimi)
    path("<slug:country_slug>/", views.country_detail, name="country_detail"),
    # Universitet siyahısı (dövlət və ya özəl)
    path(
        "<slug:country_slug>/<str:university_type>/",
        views.university_list,
        name="university_list",
    ),
    # Universitet detay səhifəsi
    path(
        "<slug:country_slug>/universitet/<slug:university_slug>/",
        views.university_detail,
        name="university_detail",
    ),
]
