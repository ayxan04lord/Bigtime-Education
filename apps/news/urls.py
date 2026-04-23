from django.urls import path
from . import views

app_name = "news"

urlpatterns = [
    # Big Time Xəbərləri
    path("bigtime-xeberleri/", views.bigtime_news, name="bigtime_news"),
    path("bigtime-xeberleri/<str:slug>/", views.bigtime_detail, name="bigtime_detail"),
    # Partnyorlar Xəbərləri
    path("partnyorlar-xeberleri/", views.partners_news, name="partners_news"),
    path(
        "partnyorlar-xeberleri/<str:slug>/",
        views.partners_detail,
        name="partners_detail",
    ),
    # Azərbaycanda Təhsil Xəbərləri
    path(
        "xeberler/", views.azerbaijan_education_news, name="azerbaijan_education_news"
    ),
    path(
        "xeberler/<str:slug>/",
        views.azerbaijan_education_detail,
        name="azerbaijan_education_detail",
    ),
    # Maraqlı
    path("maraqli/", views.maraqlı_news, name="maraqlı_news"),
    path("maraqli/<str:slug>/", views.maraqlı_detail, name="maraqlı_detail"),
    # Test linkləri
    path("test-links/", views.test_links, name="test_links"),
]
