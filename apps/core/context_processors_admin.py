"""Admin context processor for dashboard statistics"""


def admin_dashboard_stats(request):
    """Add dashboard statistics to admin context"""
    if not request.path.startswith("/admin"):
        return {}

    try:
        from apps.international_education.models import (
            University,
            Country,
            AusbildungProgram,
        )
        from apps.contact.models import Application
        from apps.study_aze.models import News
        from apps.about.models import Partner, StudentTestimonial, Announcement
        from apps.home.models import FAQ, GalleryImage, GalleryVideo, PollModel
        from apps.medical_tourism.models import (
            MedicalTourismService,
            MedicalTourismHospital,
        )
        from django.utils import timezone
        from datetime import timedelta
        from django.db.models import Count
        from django.db.models.functions import TruncDate

        # Son 30 gündə əlavə edilən müraciətlər
        thirty_days_ago = timezone.now() - timedelta(days=30)
        recent_applications = Application.objects.filter(
            created_at__gte=thirty_days_ago
        ).count()

        # Son 7 günün müraciətlərini hesabla
        seven_days_ago = timezone.now() - timedelta(days=7)
        applications_by_day = list(
            Application.objects.filter(created_at__gte=seven_days_ago)
            .annotate(date=TruncDate("created_at"))
            .values("date")
            .annotate(count=Count("id"))
            .order_by("date")
        )

        # Son 7 gün üçün data hazırla
        applications_last_7_days = []
        for i in range(7):
            date = (timezone.now() - timedelta(days=6 - i)).date()
            count = next(
                (item["count"] for item in applications_by_day if item["date"] == date),
                0,
            )
            applications_last_7_days.append(count)

        # Aktiv sorğular
        active_polls = PollModel.objects.filter(is_active=True).count()
        inactive_polls = PollModel.objects.filter(is_active=False).count()

        # Nəşr edilmiş xəbərlər
        published_news = News.objects.filter(is_published=True).count()

        # Xəbər növləri üzrə
        bigtime_news_count = News.objects.filter(
            news_type="bigtime", is_published=True
        ).count()
        maraqlı_news_count = News.objects.filter(
            news_type="maraqlı", is_published=True
        ).count()
        partners_news_count = News.objects.filter(
            news_type="partners", is_published=True
        ).count()
        azerbaijan_news_count = News.objects.filter(
            news_type="azerbaijan_education", is_published=True
        ).count()

        # Aktiv universitetlər
        active_universities = University.objects.filter(is_active=True).count()

        # Dövlət və Özəl universitetlər
        state_universities = University.objects.filter(
            university_type__name="state"
        ).count()
        private_universities = University.objects.filter(
            university_type__name="private"
        ).count()

        # Qalereya məzmunu
        gallery_images = GalleryImage.objects.filter(is_active=True).count()
        gallery_videos = GalleryVideo.objects.filter(is_active=True).count()

        # Tələbə rəyləri
        testimonials = StudentTestimonial.objects.filter(is_active=True).count()

        # Anonslar
        announcements = Announcement.objects.filter(is_published=True).count()
        announcements_pending = Announcement.objects.filter(is_published=False).count()

        # Ausbildung proqramları
        ausbildung_programs = AusbildungProgram.objects.filter(is_active=True).count()

        # Tibbi turizm
        medical_services = MedicalTourismService.objects.filter(
            is_published=True
        ).count()
        medical_hospitals = MedicalTourismHospital.objects.filter(
            is_published=True
        ).count()

        return {
            # Əsas statistikalar
            "universities_count": University.objects.count(),
            "active_universities_count": active_universities,
            "state_universities_count": state_universities,
            "private_universities_count": private_universities,
            "applications_count": Application.objects.count(),
            "recent_applications_count": recent_applications,
            "news_count": News.objects.count(),
            "published_news_count": published_news,
            "countries_count": Country.objects.count(),
            "partners_count": Partner.objects.count(),
            "faqs_count": FAQ.objects.count(),
            # Yeni statistikalar
            "testimonials_count": testimonials,
            "announcements_count": announcements,
            "announcements_pending_count": announcements_pending,
            "active_polls_count": active_polls,
            "inactive_polls_count": inactive_polls,
            "gallery_images_count": gallery_images,
            "gallery_videos_count": gallery_videos,
            "ausbildung_programs_count": ausbildung_programs,
            "medical_services_count": medical_services,
            "medical_hospitals_count": medical_hospitals,
            # Chart dataları
            "applications_last_7_days": applications_last_7_days,
            "bigtime_news_count": bigtime_news_count,
            "maraqlı_news_count": maraqlı_news_count,
            "partners_news_count": partners_news_count,
            "azerbaijan_news_count": azerbaijan_news_count,
        }
    except Exception as e:
        # Log the error for debugging
        import traceback

        print(f"Dashboard stats error: {e}")
        print(traceback.format_exc())
        return {
            "universities_count": 0,
            "active_universities_count": 0,
            "state_universities_count": 0,
            "private_universities_count": 0,
            "applications_count": 0,
            "recent_applications_count": 0,
            "news_count": 0,
            "published_news_count": 0,
            "countries_count": 0,
            "partners_count": 0,
            "faqs_count": 0,
            "testimonials_count": 0,
            "announcements_count": 0,
            "announcements_pending_count": 0,
            "active_polls_count": 0,
            "inactive_polls_count": 0,
            "gallery_images_count": 0,
            "gallery_videos_count": 0,
            "ausbildung_programs_count": 0,
            "medical_services_count": 0,
            "medical_hospitals_count": 0,
            "applications_last_7_days": [0, 0, 0, 0, 0, 0, 0],
            "bigtime_news_count": 0,
            "maraqlı_news_count": 0,
            "partners_news_count": 0,
            "azerbaijan_news_count": 0,
        }
