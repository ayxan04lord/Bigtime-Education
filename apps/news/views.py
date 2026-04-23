from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.utils.translation import get_language
from apps.core.utils import get_current_language_code
from apps.core.models import Translation
from apps.study_aze.models import News


def bigtime_news(request):
    """Big Time Xəbərləri səhifəsi"""
    current_language = get_current_language_code()

    # Big Time xəbərlərini əldə et
    news_list = News.objects.filter(news_type="bigtime", is_published=True).order_by(
        "-published_date", "-published_time", "-created_at"
    )

    # Pagination
    paginator = Paginator(news_list, 6)  # Hər səhifədə 6 xəbər
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_title": Translation.get_translation(
            "title_bigtime_news", current_language, "Big Time Xəbərləri"
        ),
        "meta_description": "BIG TIME Education-dan ən son xəbərlər və yeniliklər.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_about", current_language, "Haqqımızda"
                ),
                "url": "home:about",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_bigtime_news", current_language, "Big Time Xəbərləri"
                ),
                "url": None,
            },
        ],
        "news_list": page_obj,
        "current_language": current_language,
        "news_type": "bigtime",
        "page_obj": page_obj,
        "is_paginated": page_obj.has_other_pages(),
    }
    return render(request, "pages/news/list.html", context)


def partners_news(request):
    """Partnyorlar Xəbərləri səhifəsi"""
    current_language = get_current_language_code()

    # Partnyorlar xəbərlərini əldə et
    news_list = News.objects.filter(news_type="partners", is_published=True).order_by(
        "-published_date", "-published_time", "-created_at"
    )

    # Pagination
    paginator = Paginator(news_list, 6)  # Hər səhifədə 6 xəbər
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_title": Translation.get_translation(
            "title_partners_news", current_language, "Partnyorlar Xəbərləri"
        ),
        "meta_description": "BIG TIME Education partnyorlarından ən son xəbərlər və yeniliklər.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_about", current_language, "Haqqımızda"
                ),
                "url": "home:about",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_partners", current_language, "Partnyorlar"
                ),
                "url": "home:partners",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_partners_news",
                    current_language,
                    "Partnyorlar Xəbərləri",
                ),
                "url": "news:partners_news",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_news", current_language, "Xəbərlər"
                ),
                "url": None,
            },
        ],
        "news_list": page_obj,
        "current_language": current_language,
        "news_type": "partners",
        "page_obj": page_obj,
        "is_paginated": page_obj.has_other_pages(),
    }
    return render(request, "pages/news/list.html", context)


def azerbaijan_education_news(request):
    """Azərbaycanda Təhsil Xəbərləri səhifəsi"""
    current_language = get_current_language_code()

    # Azərbaycanda təhsil xəbərlərini əldə et
    news_list = News.objects.filter(
        news_type="azerbaijan_education", is_published=True
    ).order_by("-published_date", "-published_time", "-created_at")

    # Pagination
    paginator = Paginator(news_list, 6)  # Hər səhifədə 6 xəbər
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_title": Translation.get_translation(
            "page_title_azerbaijan_education_news", current_language, "Yeniliklər"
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
        "news_type": "azerbaijan_education",
        "page_obj": page_obj,
        "is_paginated": page_obj.has_other_pages(),
    }
    return render(request, "pages/news/list.html", context)


def bigtime_detail(request, slug):
    """Big Time xəbər detay səhifəsi"""
    current_language = get_current_language_code()

    # Xəbəri tap
    news = get_object_or_404(News, slug_az=slug, news_type="bigtime", is_published=True)

    # Baxış sayını artır
    news.view_count += 1
    news.save(update_fields=["view_count"])

    # Əlaqəli xəbərlər
    related_news = (
        News.objects.filter(news_type="bigtime", is_published=True)
        .exclude(id=news.id)
        .order_by("-published_date")[:3]
    )

    context = {
        "page_title": news.get_title(current_language),
        "meta_description": news.get_meta_description(current_language)
        or news.get_description(current_language)[:160],
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_about", current_language, "Haqqımızda"
                ),
                "url": "home:about",
            },
            {
                "title": Translation.get_translation(
                    "title_bigtime_news", current_language, "Big Time Xəbərləri"
                ),
                "url": "news:bigtime_news",
            },
            {"title": news.get_title(current_language), "url": None},
        ],
        "news": news,
        "news_title": news.get_title(current_language),
        "news_description": news.get_description(current_language),
        "news_content": news.get_content(current_language),
        "news_author": news.get_author(current_language),
        "related_news": related_news,
        "current_language": current_language,
        "news_type": "bigtime",
    }
    return render(request, "pages/news/detail.html", context)


def partners_detail(request, slug):
    """Partnyorlar xəbər detay səhifəsi"""
    current_language = get_current_language_code()

    # Xəbəri tap
    news = get_object_or_404(
        News, slug_az=slug, news_type="partners", is_published=True
    )

    # Baxış sayını artır
    news.view_count += 1
    news.save(update_fields=["view_count"])

    # Əlaqəli xəbərlər
    related_news = (
        News.objects.filter(news_type="partners", is_published=True)
        .exclude(id=news.id)
        .order_by("-published_date")[:3]
    )

    context = {
        "page_title": news.get_title(current_language),
        "meta_description": news.get_meta_description(current_language)
        or news.get_description(current_language)[:160],
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_about", current_language, "Haqqımızda"
                ),
                "url": "home:about",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_partners", current_language, "Partnyorlar"
                ),
                "url": "home:partners",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_news", current_language, "Xəbərlər"
                ),
                "url": "news:partners_news",
            },
            {"title": news.get_title(current_language), "url": None},
        ],
        "news": news,
        "news_title": news.get_title(current_language),
        "news_description": news.get_description(current_language),
        "news_content": news.get_content(current_language),
        "news_author": news.get_author(current_language),
        "related_news": related_news,
        "current_language": current_language,
        "news_type": "partners",
    }
    return render(request, "pages/news/detail.html", context)


def azerbaijan_education_detail(request, slug):
    """Azərbaycanda təhsil xəbər detay səhifəsi"""
    current_language = get_current_language_code()

    # Xəbəri tap
    news = get_object_or_404(
        News, slug_az=slug, news_type="azerbaijan_education", is_published=True
    )

    # Baxış sayını artır
    news.view_count += 1
    news.save(update_fields=["view_count"])

    # Əlaqəli xəbərlər
    related_news = (
        News.objects.filter(news_type="azerbaijan_education", is_published=True)
        .exclude(id=news.id)
        .order_by("-published_date")[:3]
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
                "url": "news:azerbaijan_education_news",
            },
            {"title": news.get_title(current_language), "url": None},
        ],
        "news": news,
        "news_title": news.get_title(current_language),
        "news_description": news.get_description(current_language),
        "news_content": news.get_content(current_language),
        "news_author": news.get_author(current_language),
        "related_news": related_news,
        "current_language": current_language,
        "news_type": "azerbaijan_education",
    }
    return render(request, "pages/news/detail.html", context)


def maraqlı_news(request):
    """Maraqlı səhifəsi"""
    current_language = get_current_language_code()

    # Maraqlı xəbərlərini əldə et
    news_list = News.objects.filter(news_type="maraqlı", is_published=True).order_by(
        "-published_date", "-published_time", "-created_at"
    )

    # Pagination
    paginator = Paginator(news_list, 6)  # Hər səhifədə 6 xəbər
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_title": Translation.get_translation(
            "title_maraqlı_news", current_language, "Maraqlı"
        ),
        "meta_description": "Maraqlı məlumatlar və məqalələr.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_maraqlı", current_language, "Maraqlı"
                ),
                "url": None,
            },
        ],
        "news_list": page_obj,
        "current_language": current_language,
        "news_type": "maraqlı",
        "page_obj": page_obj,
        "is_paginated": page_obj.has_other_pages(),
    }
    return render(request, "pages/news/list.html", context)


def maraqlı_detail(request, slug):
    """Maraqlı xəbər detay səhifəsi"""
    current_language = get_current_language_code()

    # Xəbəri tap
    news = get_object_or_404(News, slug_az=slug, news_type="maraqlı", is_published=True)

    # Baxış sayını artır
    news.view_count += 1
    news.save(update_fields=["view_count"])

    # Əlaqəli xəbərlər
    related_news = (
        News.objects.filter(news_type="maraqlı", is_published=True)
        .exclude(id=news.id)
        .order_by("-published_date")[:3]
    )

    context = {
        "page_title": news.get_title(current_language),
        "meta_description": news.get_meta_description(current_language)
        or news.get_description(current_language)[:160],
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_maraqlı", current_language, "Maraqlı"
                ),
                "url": "news:maraqlı_news",
            },
            {"title": news.get_title(current_language), "url": None},
        ],
        "news": news,
        "news_title": news.get_title(current_language),
        "news_description": news.get_description(current_language),
        "news_content": news.get_content(current_language),
        "news_author": news.get_author(current_language),
        "related_news": related_news,
        "current_language": current_language,
        "news_type": "maraqlı",
    }
    return render(request, "pages/news/detail.html", context)


def test_links(request):
    """Test linkləri səhifəsi"""
    return render(request, "test_links.html")
