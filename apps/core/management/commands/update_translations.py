from django.core.management.base import BaseCommand
from apps.core.models import Translation


class Command(BaseCommand):
    help = "Tərcümələri yeniləyir və ya yeni tərcümələr əlavə edir"

    def add_arguments(self, parser):
        parser.add_argument(
            "--key",
            type=str,
            help="Tərcümə açarı",
        )
        parser.add_argument(
            "--az",
            type=str,
            help="Azərbaycan dili tərcüməsi",
        )
        parser.add_argument(
            "--en",
            type=str,
            help="İngilis dili tərcüməsi",
        )
        parser.add_argument(
            "--ru",
            type=str,
            help="Rus dili tərcüməsi",
        )
        parser.add_argument(
            "--category",
            type=str,
            default="general",
            help="Tərcümə kateqoriyası",
        )
        parser.add_argument(
            "--description",
            type=str,
            help="Tərcümə təsviri",
        )
        parser.add_argument(
            "--list",
            action="store_true",
            help="Bütün tərcümələri siyahıya al",
        )

    def handle(self, *args, **options):
        if options["list"]:
            self.list_translations()
            return

        if not options["key"]:
            self.stdout.write(self.style.ERROR("Tərcümə açarı (--key) məcburidir"))
            return

        key = options["key"]

        # Tərcüməni tap və ya yarat
        translation, created = Translation.objects.get_or_create(
            key=key,
            defaults={
                "category": options["category"],
                "description": options["description"] or "",
                "text_az": options["az"] or "",
                "text_en": options["en"] or "",
                "text_ru": options["ru"] or "",
            },
        )

        if not created:
            # Mövcud tərcüməni yenilə
            if options["az"]:
                translation.text_az = options["az"]
            if options["en"]:
                translation.text_en = options["en"]
            if options["ru"]:
                translation.text_ru = options["ru"]
            if options["category"]:
                translation.category = options["category"]
            if options["description"]:
                translation.description = options["description"]

            translation.save()

            self.stdout.write(self.style.SUCCESS(f"Tərcümə yeniləndi: {key}"))
        else:
            self.stdout.write(self.style.SUCCESS(f"Yeni tərcümə yaradıldı: {key}"))

        # Tərcümə məlumatlarını göstər
        self.show_translation(translation)

    def list_translations(self):
        """Bütün tərcümələri siyahıya al"""
        translations = Translation.objects.all().order_by("category", "key")

        if not translations.exists():
            self.stdout.write(self.style.WARNING("Heç bir tərcümə tapılmadı"))
            return

        current_category = None
        for translation in translations:
            if translation.category != current_category:
                current_category = translation.category
                self.stdout.write(
                    self.style.HTTP_INFO(
                        f"\n=== {translation.get_category_display()} ==="
                    )
                )

            self.stdout.write(f"  {translation.key}:")
            self.stdout.write(f"    AZ: {translation.text_az}")
            self.stdout.write(f"    EN: {translation.text_en}")
            self.stdout.write(f"    RU: {translation.text_ru}")
            if translation.description:
                self.stdout.write(f"    Təsvir: {translation.description}")
            self.stdout.write("")

    def show_translation(self, translation):
        """Tərcümə məlumatlarını göstər"""
        self.stdout.write(f"\nTərcümə məlumatları:")
        self.stdout.write(f"  Açar: {translation.key}")
        self.stdout.write(f"  Kateqoriya: {translation.get_category_display()}")
        self.stdout.write(f"  AZ: {translation.text_az}")
        self.stdout.write(f"  EN: {translation.text_en}")
        self.stdout.write(f"  RU: {translation.text_ru}")
        if translation.description:
            self.stdout.write(f"  Təsvir: {translation.description}")
        self.stdout.write(
            f'  Status: {"Aktiv" if translation.is_active else "Deaktiv"}'
        )
