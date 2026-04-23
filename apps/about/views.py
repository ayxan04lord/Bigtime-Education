from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from apps.core.utils import get_current_language_code
from apps.core.models import Translation
from .models import Announcement


def announcements(request):
    """Anonslar səhifəsi"""
    current_language = get_current_language_code()

    # Nəşr edilmiş anonsları gətir
    announcements_list = Announcement.objects.filter(is_published=True).order_by(
        "-published_date", "-published_time", "-created_at"
    )

    # Pagination
    paginator = Paginator(announcements_list, 12)  # Hər səhifədə 12 anons
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_title": Translation.get_translation(
            "page_title_announcements", current_language, "Anonslar"
        ),
        "meta_description": "BIG TIME Education anonsları - yeni proqramlar, təqdimatlar və tədbirlər haqqında məlumatlar.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_about", current_language, "Haqqımızda"
                ),
                "url": "home:about",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_announcements", current_language, "Anonslar"
                ),
                "url": None,
            },
        ],
        "page_obj": page_obj,
        "announcements": page_obj,
    }
    return render(request, "pages/announcements/list.html", context)


def announcement_detail(request, slug):
    """Anons detail səhifəsi"""
    current_language = get_current_language_code()

    # Slug əsasında anonsu tap
    announcement = get_object_or_404(
        Announcement, **{f"slug_{current_language}": slug}, is_published=True
    )

    # Son 6 anonsu gətir (cari anons istisna olmaqla)
    recent_announcements = (
        Announcement.objects.filter(is_published=True)
        .exclude(id=announcement.id)
        .order_by("-published_date", "-published_time", "-created_at")[:6]
    )

    context = {
        "page_title": announcement.get_title(current_language),
        "meta_description": announcement.get_description(current_language)[:160],
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_about", current_language, "Haqqımızda"
                ),
                "url": "home:about",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_announcements", current_language, "Anonslar"
                ),
                "url": "about:announcements",
            },
            {
                "title": announcement.get_title(current_language),
                "url": None,
            },
        ],
        "announcement": announcement,
        "recent_announcements": recent_announcements,
    }
    return render(request, "pages/announcements/detail.html", context)


def testimonials_list(request):
    """Tələbə rəyləri səhifəsi"""
    from .models import StudentTestimonial

    current_language = get_current_language_code()

    # Aktiv rəyləri gətir
    testimonials_list = StudentTestimonial.objects.filter(is_active=True)

    # Pagination
    paginator = Paginator(testimonials_list, 12)  # Hər səhifədə 12 rəy
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_title": Translation.get_translation(
            "page_title_testimonials", current_language, "Tələbə Rəyləri"
        ),
        "meta_description": "BIG TIME Education tələbələrinin rəyləri və təcrübələri.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_about", current_language, "Haqqımızda"
                ),
                "url": "home:about",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_testimonials", current_language, "Tələbə Rəyləri"
                ),
                "url": None,
            },
        ],
        "page_obj": page_obj,
        "testimonials": page_obj,
    }
    return render(request, "pages/testimonials/list.html", context)
