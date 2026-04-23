"""
Sitemap configuration for BIG TIME Education website
"""

from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from apps.international_education.models import Country, University as IntlUniversity
from apps.study_aze.models import University, News
from apps.home.models import FAQ
from apps.about.models import SuccessStory, StudentTestimonial


class StaticViewSitemap(Sitemap):
    """Static pages sitemap"""

    priority = 0.8
    changefreq = "weekly"
    protocol = "https"

    def items(self):
        return [
            "home:index",
            "home:about",
            "contact:index",
            "home:faq",
            "work_abroad:index",
            "visa_documents:index",
            "study_aze:universities",
            "study_aze:innovations",
            # "international_education:ausbildung_germany",
            "international_education:ausbildung_programs",
        ]

    def location(self, item):
        return reverse(item)


class CountrySitemap(Sitemap):
    """International education countries sitemap"""

    changefreq = "weekly"
    priority = 0.7
    protocol = "https"

    def items(self):
        return Country.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return reverse(
            "international_education:country_detail",
            kwargs={"country_slug": obj.slug_az},
        )


class UniversitySitemap(Sitemap):
    """International universities sitemap"""

    changefreq = "monthly"
    priority = 0.6
    protocol = "https"

    def items(self):
        return IntlUniversity.objects.filter(is_active=True).select_related("country")

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        if obj.country:
            return reverse(
                "international_education:university_detail",
                kwargs={
                    "country_slug": obj.country.slug_az,
                    "university_slug": obj.slug_az,
                },
            )
        return None


class AzeUniversitySitemap(Sitemap):
    """Azerbaijan universities sitemap"""

    changefreq = "monthly"
    priority = 0.6
    protocol = "https"

    def items(self):
        return University.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        # Study aze universities üçün ümumi səhifəyə yönləndir
        return reverse("study_aze:universities")


class NewsSitemap(Sitemap):
    """News sitemap"""

    changefreq = "daily"
    priority = 0.5
    protocol = "https"

    def items(self):
        return News.objects.filter(is_published=True)

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return reverse("study_aze:blog_detail", kwargs={"slug": obj.slug_az})


class FAQSitemap(Sitemap):
    """FAQ sitemap"""

    changefreq = "monthly"
    priority = 0.4
    protocol = "https"

    def items(self):
        return FAQ.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return reverse("home:faq") + f"#{obj.id}"


# Sitemap dictionary
sitemaps = {
    "static": StaticViewSitemap,
    "countries": CountrySitemap,
    "universities": UniversitySitemap,
    "aze_universities": AzeUniversitySitemap,
    "news": NewsSitemap,
    "faq": FAQSitemap,
}
