from django.core.management.base import BaseCommand
from apps.core.models import SiteSettings


class Command(BaseCommand):
    help = "Site settings test məlumatları yaradır"

    def handle(self, *args, **options):
        self.stdout.write("Site settings yaradılır...")

        # Site settings yarad və ya yenilə
        site_settings, created = SiteSettings.objects.get_or_create(
            pk=1,  # Yalnız bir obyekt olsun
            defaults={
                "phone_primary": "+994 50 123 45 67",
                "phone_secondary": "+994 51 987 65 43",
                "email_primary": "info@bigtime.az",
                "email_secondary": "contact@bigtime.az",
                "address": "Bakı şəhəri, Nəsimi rayonu, Azadlıq prospekti 123",
                "city": "Bakı",
                "country": "Azərbaycan",
                "working_hours_weekdays": "Bazar ertəsi - Cümə: 09:00 - 18:00",
                "working_hours_weekend": "Şənbə: 10:00 - 15:00, Bazar: Bağlı",
                "facebook_url": "https://facebook.com/bigtimeeducation",
                "instagram_url": "https://instagram.com/bigtimeeducation",
                "linkedin_url": "https://linkedin.com/company/bigtimeeducation",
                "twitter_url": "https://twitter.com/bigtimeeducation",
                "youtube_url": "https://youtube.com/@bigtimeeducation",
                "whatsapp_number": "+994501234567",
                "site_name": "BIG TIME Education",
                "site_description": "Xaricdə təhsil üçün ən etibarlı tərəfdaşınız. Gələcəyinizə investisiya edin!",
            },
        )

        if created:
            self.stdout.write(f"Site settings yaradıldı")
        else:
            # Mövcud obyekti yenilə
            site_settings.phone_primary = "+994 50 123 45 67"
            site_settings.phone_secondary = "+994 51 987 65 43"
            site_settings.email_primary = "info@bigtime.az"
            site_settings.email_secondary = "contact@bigtime.az"
            site_settings.address = "Bakı şəhəri, Nəsimi rayonu, Azadlıq prospekti 123"
            site_settings.city = "Bakı"
            site_settings.country = "Azərbaycan"
            site_settings.working_hours_weekdays = "Bazar ertəsi - Cümə: 09:00 - 18:00"
            site_settings.working_hours_weekend = "Şənbə: 10:00 - 15:00, Bazar: Bağlı"
            site_settings.facebook_url = "https://facebook.com/bigtimeeducation"
            site_settings.instagram_url = "https://instagram.com/bigtimeeducation"
            site_settings.linkedin_url = "https://linkedin.com/company/bigtimeeducation"
            site_settings.twitter_url = "https://twitter.com/bigtimeeducation"
            site_settings.youtube_url = "https://youtube.com/@bigtimeeducation"
            site_settings.whatsapp_number = "+994501234567"
            site_settings.site_name = "BIG TIME Education"
            site_settings.site_description = "Xaricdə təhsil üçün ən etibarlı tərəfdaşınız. Gələcəyinizə investisiya edin!"
            site_settings.save()
            self.stdout.write(f"Site settings yeniləndi")

        self.stdout.write(
            self.style.SUCCESS("Site settings uğurla yaradıldı/yeniləndi!")
        )
