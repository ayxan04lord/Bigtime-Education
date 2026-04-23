from django.core.management.base import BaseCommand
from apps.international_education.models import UniversityType


class Command(BaseCommand):
    help = "Universitet növlərini yaradır (Dövlət və Özəl)"

    def handle(self, *args, **options):
        types = [
            {"name": "state"},
            {"name": "private"},
        ]

        for type_data in types:
            obj, created = UniversityType.objects.get_or_create(name=type_data["name"])
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f"✓ {obj.get_name_display()} növü yaradıldı")
                )
            else:
                self.stdout.write(
                    self.style.WARNING(
                        f"- {obj.get_name_display()} növü artıq mövcuddur"
                    )
                )

        self.stdout.write(self.style.SUCCESS("\n✓ Bütün növlər hazırdır!"))
