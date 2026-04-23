from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import (
    MedicalTourismInfo,
    MedicalTourismCountryInfo,
    MedicalTourismService,
    MedicalTourismHospital,
)
from apps.international_education.models import Country


def index(request):
    """Tibbi Turizm ana səhifəsi"""
    # Əsas məlumat
    try:
        main_info = MedicalTourismInfo.objects.filter(is_active=True).first()
    except:
        main_info = None

    # Tibbi turizm məlumatı olan ölkələr
    countries = Country.objects.filter(
        is_active=True, medical_tourism_info__is_active=True
    ).distinct()

    breadcrumb_items = [
        {"title": "Tibbi Turizm", "url": None},
    ]

    context = {
        "main_info": main_info,
        "countries": countries,
        "breadcrumb_items": breadcrumb_items,
    }
    return render(request, "pages/medical_tourism/index.html", context)


def services(request):
    """Bütün xidmətlər"""
    services_list = MedicalTourismService.objects.filter(is_published=True)

    paginator = Paginator(services_list, 9)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_obj": page_obj,
    }
    return render(request, "pages/medical_tourism/services.html", context)


def service_detail(request, slug):
    """Xidmət detalları"""
    service = get_object_or_404(MedicalTourismService, slug_az=slug, is_published=True)
    related_services = MedicalTourismService.objects.filter(is_published=True).exclude(
        id=service.id
    )[:3]

    context = {
        "service": service,
        "related_services": related_services,
    }
    return render(request, "pages/medical_tourism/service_detail.html", context)


def countries(request):
    """Bütün ölkələr"""
    countries_list = Country.objects.filter(is_active=True)

    context = {
        "countries": countries_list,
    }
    return render(request, "pages/medical_tourism/countries.html", context)


def country_detail(request, slug):
    """Ölkə detalları"""
    country = get_object_or_404(Country, slug_az=slug, is_active=True)

    # Ölkə üçün tibbi turizm məlumatı
    try:
        country_info = country.medical_tourism_info
    except:
        country_info = None

    hospitals = MedicalTourismHospital.objects.filter(
        country=country, is_published=True
    )

    breadcrumb_items = [
        {"title": "Tibbi Turizm", "url": "/tibbi-turizm/"},
        {"title": country.name_az, "url": None},
    ]

    context = {
        "country": country,
        "country_info": country_info,
        "hospitals": hospitals,
        "breadcrumb_items": breadcrumb_items,
    }
    return render(request, "pages/medical_tourism/country_detail.html", context)


def hospital_detail(request, slug):
    """Xəstəxana detalları"""
    hospital = get_object_or_404(
        MedicalTourismHospital, slug_az=slug, is_published=True
    )

    context = {
        "hospital": hospital,
    }
    return render(request, "pages/medical_tourism/hospital_detail.html", context)
