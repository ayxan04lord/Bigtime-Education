from django.shortcuts import render
from apps.about.models import StudentTestimonial, SuccessStory, Partner
from apps.home.models import FAQ, HeroSection, PollModel
from apps.home.gallery_models import GalleryImage, GalleryVideo
from apps.international_education.models import University
from apps.study_aze.models import News
from apps.core.utils import get_current_language_code
from apps.core.models import Translation


def index(request):
    """Ana səhifə view"""
    # Cari dili əldə et
    current_language = get_current_language_code()

    # Aktiv tələbə rəylərini gətir
    testimonials = StudentTestimonial.objects.filter(is_active=True)[:6]  # İlk 6 rəy
    total_testimonials = StudentTestimonial.objects.filter(is_active=True).count()

    # Aktiv FAQ-ları gətir
    faqs = FAQ.objects.filter(is_active=True)[:6]  # İlk 6 FAQ

    # Aktiv universitetləri gətir (maksimum 6)
    universities = University.objects.filter(is_active=True).select_related("country")[
        :6
    ]
    # Aktiv hero section gətir (ən son yaradılan)
    hero_section = HeroSection.objects.filter(is_active=True).first()
    # Aktiv partnyorları gətir
    partners = Partner.objects.filter(is_active=True)

    # Son Big Time xəbərlərini gətir (6 ədəd)
    bigtime_news = News.objects.filter(news_type="bigtime", is_published=True).order_by(
        "-published_date", "-published_time", "-created_at"
    )[:6]
    total_bigtime_news = News.objects.filter(
        news_type="bigtime", is_published=True
    ).count()

    # Son Maraqlı xəbərlərini gətir (6 ədəd)
    maraqlı_news = News.objects.filter(news_type="maraqlı", is_published=True).order_by(
        "-published_date", "-published_time", "-created_at"
    )[:6]
    total_maraqlı_news = News.objects.filter(
        news_type="maraqlı", is_published=True
    ).count()

    # Qalereya şəkilləri və videoları gətir
    gallery_images = GalleryImage.objects.filter(is_active=True)[:8]  # İlk 8 şəkil
    gallery_videos = GalleryVideo.objects.filter(is_active=True)[:4]  # İlk 4 video

    # Total sayları hesabla
    total_gallery_images = GalleryImage.objects.filter(is_active=True).count()
    total_gallery_videos = GalleryVideo.objects.filter(is_active=True).count()
    # Aktiv sorğu gətir
    active_poll = PollModel.objects.filter(is_active=True).first()

    # İstifadəçinin IP-ni əldə et
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        user_ip = x_forwarded_for.split(",")[0]
    else:
        user_ip = request.META.get("REMOTE_ADDR")

    # İstifadəçinin cavabladığı sorğuları tap
    voted_polls = []
    if active_poll:
        from apps.home.models import PollVoteModel

        # Bütün aktiv sorğuları tap
        all_polls = PollModel.objects.filter(is_active=True).order_by("id")
        voted_poll_ids = list(
            PollVoteModel.objects.filter(ip_address=user_ip).values_list(
                "poll_id", flat=True
            )
        )

        # Səs verilmiş sorğuları tap (nəticələrlə birlikdə)
        voted_polls = PollModel.objects.filter(id__in=voted_poll_ids).order_by("id")

        has_voted = PollVoteModel.objects.filter(
            poll=active_poll, ip_address=user_ip
        ).exists()

        # Əgər cavablayıbsa, növbəti sorğunu tap
        if has_voted:
            # Cavablanmamış ilk sorğunu tap
            for poll in all_polls:
                if poll.id not in voted_poll_ids:
                    active_poll = poll
                    break
            else:
                # Hamısına cavab verilib
                active_poll = None

    context = {
        "page_title": Translation.get_translation(
            "page_title_home", current_language, "Ana Səhifə"
        ),
        "meta_description": "BIG TIME Education - Rusiya universitetlərində keyfiyyətli təhsil üçün ən etibarlı tərəfdaşınız.",
        "testimonials": testimonials,
        "total_testimonials": total_testimonials,
        "faqs": faqs,
        "universities": universities,
        "hero_section": hero_section,
        "partners": partners,
        "bigtime_news": bigtime_news,
        "total_bigtime_news": total_bigtime_news,
        "maraqlı_news": maraqlı_news,
        "total_maraqlı_news": total_maraqlı_news,
        "gallery_images": gallery_images,
        "gallery_videos": gallery_videos,
        "total_gallery_images": total_gallery_images,
        "total_gallery_videos": total_gallery_videos,
        "active_poll": active_poll,
        "voted_polls": voted_polls,
    }
    return render(request, "pages/home/index.html", context)


def about(request):
    """Haqqımızda səhifəsi view"""
    # Cari dili əldə et
    current_language = get_current_language_code()

    # Aktiv tələbə rəylərini gətir
    testimonials = StudentTestimonial.objects.filter(is_active=True)
    # Aktiv uğur hekayələrini gətir
    success_stories = SuccessStory.objects.filter(is_active=True)[:6]
    # Aktiv partnyorları gətir
    partners = Partner.objects.filter(is_active=True)

    context = {
        "page_title": Translation.get_translation(
            "page_title_about", current_language, "Haqqımızda"
        ),
        "meta_description": "BIG TIME Education haqqında ətraflı məlumat. 15 illik təcrübə, minlərlə uğurlu tələbə və beynəlxalq əməkdaşlıq.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_about", current_language, "Haqqımızda"
                ),
                "url": None,
            }
        ],
        "testimonials": testimonials,
        "success_stories": success_stories,
        "partners": partners,
    }
    return render(request, "pages/about/index.html", context)


def faq(request):
    """FAQ səhifəsi view"""
    # Cari dili əldə et
    current_language = get_current_language_code()

    # Aktiv FAQ-ları gətir
    faqs = FAQ.objects.filter(is_active=True)

    context = {
        "page_title": Translation.get_translation(
            "page_title_faq", current_language, "Tez-tez verilən Suallar"
        ),
        "meta_description": "BIG TIME Education haqqında tez-tez verilən suallar və cavabları. Qəbul şərtləri, təhsil haqqı, viza prosesi və digər məlumatlar.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_faq", current_language, "FAQ"
                ),
                "url": None,
            }
        ],
        "faqs": faqs,
    }
    return render(request, "pages/faq/index.html", context)


def partners(request):
    """Partnyorlar səhifəsi view"""
    # Cari dili əldə et
    current_language = get_current_language_code()

    # Aktiv partnyorları gətir
    partners = Partner.objects.filter(is_active=True)

    context = {
        "page_title": Translation.get_translation(
            "page_title_partners", current_language, "Partnyorlar"
        ),
        "meta_description": "BIG TIME Education-un partnyorları - dünyada tanınan universitetlər və təhsil müəssisələri.",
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
                "url": None,
            },
        ],
        "partners": partners,
    }
    return render(request, "pages/partners/index.html", context)


from django.http import JsonResponse
from django.views.decorators.http import require_POST
from apps.home.models import PollModel, PollOptionModel, PollVoteModel


def get_client_ip(request):
    """İstifadəçinin IP ünvanını əldə et"""
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0]
    else:
        ip = request.META.get("REMOTE_ADDR")
    return ip


@require_POST
def poll_vote(request):
    """Sorğuya səs vermə və ya səsi dəyişmə"""
    try:
        poll_id = request.POST.get("poll_id")
        option_id = request.POST.get("option_id")

        if not poll_id or not option_id:
            return JsonResponse(
                {"success": False, "error": "Məlumat eksikdir"}, status=400
            )

        poll = PollModel.objects.get(id=poll_id, is_active=True)
        new_option = PollOptionModel.objects.get(id=option_id, poll=poll)

        # IP yoxla
        ip_address = get_client_ip(request)

        # Sorğu bitibmi?
        if poll.is_expired():
            return JsonResponse({"success": False, "error": "Sorğu bitib"}, status=400)

        # Əvvəlcədən səs veribmi?
        existing_vote = PollVoteModel.objects.filter(
            poll=poll, ip_address=ip_address
        ).first()

        if existing_vote:
            # Səsi dəyiş
            old_option = existing_vote.option

            # Əgər eyni variantdırsa, xəta ver
            if old_option.id == new_option.id:
                return JsonResponse(
                    {"success": False, "error": "Siz artıq bu varianta səs vermisiz"},
                    status=400,
                )

            # Köhnə variantdan səsi sil
            old_option.vote_count = max(0, old_option.vote_count - 1)
            old_option.save()

            # Yeni varianta səs əlavə et
            new_option.vote_count += 1
            new_option.save()

            # Səs qeydini yenilə
            existing_vote.option = new_option
            existing_vote.save()

            message = "Səsiniz uğurla dəyişdirildi"
        else:
            # Yeni səs ver
            PollVoteModel.objects.create(
                poll=poll, option=new_option, ip_address=ip_address
            )
            new_option.vote_count += 1
            new_option.save()

            message = "Səsiniz qeydə alındı"

        # Nəticələri qaytır
        results = []
        for opt in poll.options.all():
            results.append(
                {
                    "id": opt.id,
                    "text": opt.text_az,
                    "votes": opt.vote_count,
                    "percentage": opt.get_percentage(),
                }
            )

        # Növbəti sorğunu tap
        next_poll = None
        all_polls = PollModel.objects.filter(is_active=True).order_by("id")
        voted_poll_ids = PollVoteModel.objects.filter(
            ip_address=ip_address
        ).values_list("poll_id", flat=True)

        for p in all_polls:
            if p.id not in voted_poll_ids:
                next_poll = {
                    "id": p.id,
                    "question": p.question_az,
                    "options": [
                        {"id": opt.id, "text": opt.text_az} for opt in p.options.all()
                    ],
                }
                break

        response_data = {
            "success": True,
            "results": results,
            "total_votes": poll.total_votes(),
            "message": message,
        }

        if next_poll:
            response_data["next_poll"] = next_poll

        return JsonResponse(response_data)

    except PollModel.DoesNotExist:
        return JsonResponse({"success": False, "error": "Sorğu tapılmadı"}, status=404)
    except PollOptionModel.DoesNotExist:
        return JsonResponse(
            {"success": False, "error": "Variant tapılmadı"}, status=404
        )
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)
        next_poll = None
        all_polls = PollModel.objects.filter(is_active=True).order_by("id")
        voted_poll_ids = PollVoteModel.objects.filter(
            ip_address=ip_address
        ).values_list("poll_id", flat=True)

        for p in all_polls:
            if p.id not in voted_poll_ids:
                next_poll = {
                    "id": p.id,
                    "question": p.question_az,
                    "options": [
                        {"id": opt.id, "text": opt.text_az} for opt in p.options.all()
                    ],
                }
                break

        response_data = {
            "success": True,
            "results": results,
            "total_votes": poll.total_votes(),
        }

        if next_poll:
            response_data["next_poll"] = next_poll

        return JsonResponse(response_data)

    except PollModel.DoesNotExist:
        return JsonResponse({"success": False, "error": "Sorğu tapılmadı"}, status=404)
    except PollOptionModel.DoesNotExist:
        return JsonResponse(
            {"success": False, "error": "Variant tapılmadı"}, status=404
        )
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)


def gallery(request):
    """Qalereya səhifəsi - bütün şəkil və videolar"""
    from django.core.paginator import Paginator

    current_language = get_current_language_code()

    # Bütün aktiv şəkil və videoları gətir
    all_images = GalleryImage.objects.filter(is_active=True)
    all_videos = GalleryVideo.objects.filter(is_active=True)

    # Pagination for images
    images_paginator = Paginator(all_images, 16)  # 16 şəkil hər səhifədə
    images_page = request.GET.get("images_page", 1)
    images_obj = images_paginator.get_page(images_page)

    # Pagination for videos
    videos_paginator = Paginator(all_videos, 12)  # 12 video hər səhifədə
    videos_page = request.GET.get("videos_page", 1)
    videos_obj = videos_paginator.get_page(videos_page)

    context = {
        "page_title": Translation.get_translation(
            "page_title_gallery", current_language, "Qalereya"
        ),
        "meta_description": "BIG TIME Education qalereya - şəkillər və videolar",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_home", current_language, "Ana Səhifə"
                ),
                "url": "home:index",
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_gallery", current_language, "Qalereya"
                ),
                "url": None,
            },
        ],
        "images_obj": images_obj,
        "videos_obj": videos_obj,
        "gallery_images": images_obj,
        "gallery_videos": videos_obj,
    }
    return render(request, "pages/gallery/list.html", context)
