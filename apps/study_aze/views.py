from django.shortcuts import render, get_object_or_404
from django.utils.translation import get_language
from apps.core.utils import get_current_language_code
from apps.core.models import Translation
from .models import (
    University,
    UniversityType,
    News,
)


def universities(request):
    """Universitetlər səhifəsi view - Dinamik məlumatlar"""
    current_language = get_current_language_code()

    # Dövlət universitetlərini əldə et
    government_universities = University.objects.filter(
        university_type__type=UniversityType.GOVERNMENT, is_active=True
    ).order_by("order", "name_az")

    # Özəl universitetləri əldə et
    private_universities = University.objects.filter(
        university_type__type=UniversityType.PRIVATE, is_active=True
    ).order_by("order", "name_az")

    context = {
        "page_title": Translation.get_translation(
            "page_title_universities", current_language, "Universitetlər"
        ),
        "meta_description": "Azərbaycandakı universitetlər haqqında məlumat. Dövlət və özəl universitetlər, qəbul şərtləri və ixtisaslar.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_azerbaijan_education",
                    current_language,
                    "Azərbaycanda Təhsil",
                ),
                "url": None,
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_universities", current_language, "Universitetlər"
                ),
                "url": None,
            },
        ],
        "current_language": current_language,
        "government_universities": government_universities,
        "private_universities": private_universities,
    }
    return render(request, "pages/study_aze/universities/index.html", context)


def innovations(request):
    """Yeniliklər səhifəsi view - Dinamik xəbərlər"""
    current_language = get_current_language_code()

    # Azərbaycanda təhsil xəbərlərini əldə et
    news_list = News.objects.filter(
        news_type="azerbaijan_education", is_published=True
    ).order_by("-published_date", "-published_time", "-created_at")

    # Pagination əlavə et
    from django.core.paginator import Paginator

    paginator = Paginator(news_list, 6)  # Hər səhifədə 6 xəbər
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_title": Translation.get_translation(
            "page_title_innovations", current_language, "Yeniliklər"
        ),
        "meta_description": "Azərbaycanda təhsil sahəsindəki yeniliklər, xəbərlər və inkişaflar haqqında son məlumatlar.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_azerbaijan_education",
                    current_language,
                    "Azərbaycanda Təhsil",
                ),
                "url": None,
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_innovations", current_language, "Yeniliklər"
                ),
                "url": None,
            },
        ],
        "news_list": page_obj,
        "current_language": current_language,
        "page_obj": page_obj,
        "is_paginated": page_obj.has_other_pages(),
    }
    return render(request, "pages/study_aze/innovations/index.html", context)


def blog_detail(request, slug):
    """Xəbər detay səhifəsi - Dinamik"""
    current_language = get_current_language_code()

    # Slug-a görə xəbəri tap
    news = get_object_or_404(
        News, slug_az=slug, news_type="azerbaijan_education", is_published=True
    )

    context = {
        "page_title": news.get_title(current_language),
        "meta_description": news.get_meta_description(current_language)
        or news.get_description(current_language)[:160],
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_azerbaijan_education",
                    current_language,
                    "Azərbaycanda Təhsil",
                ),
                "url": None,
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_innovations", current_language, "Yeniliklər"
                ),
                "url": "/azerb-tehsil/yenilikler/",
            },
            {"title": news.get_title(current_language), "url": None},
        ],
        "news": news,
        "current_language": current_language,
    }
    return render(request, "pages/study_aze/innovations/blog_detail.html", context)


def university_detail(request, university_id):
    """Universitet detalları səhifəsi"""
    current_language = get_current_language_code()

    # Universiteti əldə et
    university = get_object_or_404(University, id=university_id, is_active=True)

    context = {
        "page_title": university.get_name(current_language),
        "meta_description": university.get_description(current_language)[:160],
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_azerbaijan_education",
                    current_language,
                    "Azərbaycanda Təhsil",
                ),
                "url": None,
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_universities", current_language, "Universitetlər"
                ),
                "url": "/azerb-tehsil/universitetler/",
            },
            {"title": university.get_name(current_language), "url": None},
        ],
        "university": university,
        "current_language": current_language,
    }
    return render(request, "pages/study_aze/universities/detail.html", context)


def universities_by_type(request, university_type):
    """Növə görə universitetlər (dövlət/özəl)"""
    current_language = get_current_language_code()

    # Universitet növünü yoxla
    if university_type not in ["government", "private"]:
        return render(request, "404.html", status=404)

    # Universitetləri əldə et
    universities = University.objects.filter(
        university_type__type=university_type, is_active=True
    ).order_by("order", "name_az")

    # Səhifə başlığını təyin et
    if university_type == "government":
        page_title = Translation.get_translation(
            "page_title_government_universities",
            current_language,
            "Dövlət Universitetləri",
        )
        section_title = Translation.get_translation(
            "page_title_government_universities",
            current_language,
            "Dövlət Universitetləri",
        )
    else:
        page_title = Translation.get_translation(
            "page_title_private_universities", current_language, "Özəl Universitetlər"
        )
        section_title = Translation.get_translation(
            "page_title_private_universities", current_language, "Özəl Universitetlər"
        )

    context = {
        "page_title": page_title,
        "section_title": section_title,
        "meta_description": f"Azərbaycandakı {section_title.lower()} haqqında ətraflı məlumat.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_azerbaijan_education",
                    current_language,
                    "Azərbaycanda Təhsil",
                ),
                "url": None,
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_universities", current_language, "Universitetlər"
                ),
                "url": "/azerb-tehsil/universitetler/",
            },
            {"title": section_title, "url": None},
        ],
        "universities": universities,
        "university_type": university_type,
        "current_language": current_language,
    }
    return render(request, "pages/study_aze/universities/by_type.html", context)


def test_multilingual(request):
    """Çoxdilli funksionallığı test etmək üçün view"""
    current_language = get_current_language_code()

    # Yeni çoxdilli universitetləri əldə et
    government_universities = University.objects.filter(
        university_type__type=UniversityType.GOVERNMENT, is_active=True
    ).order_by("order", "name_az")

    private_universities = University.objects.filter(
        university_type__type=UniversityType.PRIVATE, is_active=True
    ).order_by("order", "name_az")

    context = {
        "government_universities": government_universities,
        "private_universities": private_universities,
        "current_language": current_language,
    }
    return render(request, "test_multilingual.html", context)
