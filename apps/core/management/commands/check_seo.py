"""
Management command to check SEO status of the website
"""

from django.core.management.base import BaseCommand
from django.urls import reverse
from django.test import Client
from django.conf import settings
from apps.international_education.models import Country, University as IntlUniversity
from apps.study_aze.models import University as AzeUniversity, News
from apps.home.models import FAQ


class Command(BaseCommand):
    help = "Check SEO status of website pages"

    def add_arguments(self, parser):
        parser.add_argument(
            "--verbose",
            action="store_true",
            help="Show detailed information",
        )

    def handle(self, *args, **options):
        self.verbose = options["verbose"]
        client = Client()

        self.stdout.write(self.style.SUCCESS("🔍 SEO Status Check Started"))

        # Check static pages
        self.check_static_pages(client)

        # Check dynamic pages
        self.check_dynamic_pages(client)

        # Check sitemap
        self.check_sitemap(client)

        # Check robots.txt
        self.check_robots(client)

        self.stdout.write(self.style.SUCCESS("✅ SEO Status Check Completed"))

    def check_static_pages(self, client):
        """Check static pages SEO"""
        self.stdout.write("\n📄 Checking Static Pages...")

        static_pages = [
            ("/", "Home Page"),
            ("/haqqimizda/", "About Page"),
            ("/elaqe/", "Contact Page"),
            ("/faq/", "FAQ Page"),
            ("/xaricde-is/", "Work Abroad Page"),
            ("/viza-senedler/", "Visa Documents Page"),
            ("/azerb-tehsil/universitetler/", "Study in Azerbaijan Page"),
            ("/beynelxalq-tehsil/ausbildung/almaniya/", "International Education Page"),
        ]

        for url, name in static_pages:
            try:
                response = client.get(url)
                if response.status_code == 200:
                    self.stdout.write(f"  ✅ {name}: OK")
                    if self.verbose:
                        self.check_page_seo(response, name)
                else:
                    self.stdout.write(f"  ❌ {name}: {response.status_code}")
            except Exception as e:
                self.stdout.write(f"  ❌ {name}: Error - {str(e)}")

    def check_dynamic_pages(self, client):
        """Check dynamic pages SEO"""
        self.stdout.write("\n🏛️ Checking Dynamic Pages...")

        # Check countries
        countries = Country.objects.filter(is_active=True)[:3]  # Sample
        for country in countries:
            url = f"/beynelxalq-tehsil/{country.slug_az}/"
            try:
                response = client.get(url)
                if response.status_code == 200:
                    self.stdout.write(f"  ✅ Country: {country.name_az}")
                else:
                    self.stdout.write(
                        f"  ❌ Country: {country.name_az} - {response.status_code}"
                    )
            except Exception as e:
                self.stdout.write(f"  ❌ Country: {country.name_az} - Error")

        # Check universities
        universities = IntlUniversity.objects.filter(is_active=True).select_related(
            "country"
        )[:3]
        for uni in universities:
            if uni.country:
                url = f"/beynelxalq-tehsil/{uni.country.slug_az}/universitet/{uni.slug_az}/"
                try:
                    response = client.get(url)
                    if response.status_code == 200:
                        self.stdout.write(f"  ✅ University: {uni.name_az}")
                    else:
                        self.stdout.write(
                            f"  ❌ University: {uni.name_az} - {response.status_code}"
                        )
                except Exception as e:
                    self.stdout.write(f"  ❌ University: {uni.name_az} - Error")

    def check_sitemap(self, client):
        """Check sitemap.xml"""
        self.stdout.write("\n🗺️ Checking Sitemap...")

        try:
            response = client.get("/sitemap.xml")
            if response.status_code == 200:
                self.stdout.write("  ✅ Sitemap.xml: OK")
                if self.verbose:
                    content = response.content.decode("utf-8")
                    url_count = content.count("<url>")
                    self.stdout.write(f"    📊 Total URLs: {url_count}")
            else:
                self.stdout.write(f"  ❌ Sitemap.xml: {response.status_code}")
        except Exception as e:
            self.stdout.write(f"  ❌ Sitemap.xml: Error - {str(e)}")

    def check_robots(self, client):
        """Check robots.txt"""
        self.stdout.write("\n🤖 Checking Robots.txt...")

        try:
            response = client.get("/robots.txt")
            if response.status_code == 200:
                self.stdout.write("  ✅ Robots.txt: OK")
                if self.verbose:
                    content = response.content.decode("utf-8")
                    if "Sitemap:" in content:
                        self.stdout.write("    ✅ Sitemap reference found")
                    if "Disallow: /admin/" in content:
                        self.stdout.write("    ✅ Admin area blocked")
            else:
                self.stdout.write(f"  ❌ Robots.txt: {response.status_code}")
        except Exception as e:
            self.stdout.write(f"  ❌ Robots.txt: Error - {str(e)}")

    def check_page_seo(self, response, page_name):
        """Check individual page SEO elements"""
        content = response.content.decode("utf-8")

        # Check title
        if "<title>" in content:
            self.stdout.write("    ✅ Title tag found")
        else:
            self.stdout.write("    ❌ Title tag missing")

        # Check meta description
        if 'name="description"' in content:
            self.stdout.write("    ✅ Meta description found")
        else:
            self.stdout.write("    ❌ Meta description missing")

        # Check canonical URL
        if 'rel="canonical"' in content:
            self.stdout.write("    ✅ Canonical URL found")
        else:
            self.stdout.write("    ❌ Canonical URL missing")

        # Check structured data
        if "application/ld+json" in content:
            self.stdout.write("    ✅ Structured data found")
        else:
            self.stdout.write("    ❌ Structured data missing")
