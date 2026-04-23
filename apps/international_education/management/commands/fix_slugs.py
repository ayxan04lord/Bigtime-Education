from django.core.management.base import BaseCommand
from apps.international_education.models import Country, University


class Command(BaseCommand):
    help = "Fix slug fields - set empty strings for NULL values"

    def handle(self, *args, **options):
        # Country sluglarını düzəlt
        countries = Country.objects.all()
        for country in countries:
            changed = False
            if not country.slug_az:
                country.slug_az = ""
                changed = True
            if not country.slug_en:
                country.slug_en = ""
                changed = True
            if not country.slug_ru:
                country.slug_ru = ""
                changed = True

            if changed:
                country.save()
                self.stdout.write(
                    self.style.SUCCESS(f"✓ Country fixed: {country.name_az}")
                )

        # University sluglarını düzəlt
        universities = University.objects.all()
        for uni in universities:
            changed = False
            if not uni.slug_az:
                uni.slug_az = ""
                changed = True
            if not uni.slug_en:
                uni.slug_en = ""
                changed = True
            if not uni.slug_ru:
                uni.slug_ru = ""
                changed = True

            if changed:
                uni.save()
                self.stdout.write(
                    self.style.SUCCESS(f"✓ University fixed: {uni.name_az}")
                )

        self.stdout.write(self.style.SUCCESS("\n✅ All slugs fixed successfully!"))
