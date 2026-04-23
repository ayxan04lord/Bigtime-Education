from django.core.management.base import BaseCommand
from apps.core.permissions import PermissionManager


class Command(BaseCommand):
    help = "Permission sistemini qurur və kontent menecer yaradır"

    def add_arguments(self, parser):
        parser.add_argument(
            "--create-user",
            action="store_true",
            help="Kontent menecer istifadəçisini yaradır",
        )
        parser.add_argument(
            "--username",
            type=str,
            default="content_manager",
            help="Kontent menecer istifadəçi adı (default: content_manager)",
        )
        parser.add_argument(
            "--email",
            type=str,
            default="content@bigtime.az",
            help="Kontent menecer email (default: content@bigtime.az)",
        )
        parser.add_argument(
            "--password",
            type=str,
            default="content123",
            help="Kontent menecer şifrəsi (default: content123)",
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("🚀 Permission sistemi qurulur..."))

        try:
            # Kontent Menecer qrupunu yarat
            group = PermissionManager.create_content_manager_group()

            # Default permissionları təyin et
            PermissionManager.setup_default_content_manager_permissions()

            self.stdout.write(
                self.style.SUCCESS(
                    "✅ Kontent Menecer qrupu və permissionları yaradıldı"
                )
            )

            # İstifadəçi yaratmaq istəyirsə
            if options["create_user"]:
                user = PermissionManager.create_content_manager_user(
                    username=options["username"],
                    email=options["email"],
                    password=options["password"],
                )

                self.stdout.write(
                    self.style.SUCCESS(f"✅ Kontent Menecer istifadəçisi yaradıldı:")
                )
                self.stdout.write(f"   İstifadəçi adı: {user.username}")
                self.stdout.write(f"   Email: {user.email}")
                self.stdout.write(f'   Şifrə: {options["password"]}')
                self.stdout.write(f"   Admin panel: /admin/")

            # Bütün permissionları göstər
            self.stdout.write("\n📋 Mövcud permissionlar:")
            all_permissions = PermissionManager.get_all_permissions()

            for app_name, models in all_permissions.items():
                self.stdout.write(f"\n🔹 {app_name.upper()}:")
                for model_name, permissions in models.items():
                    perm_types = [p["type"] for p in permissions]
                    self.stdout.write(f'   - {model_name}: {", ".join(perm_types)}')

            self.stdout.write(
                self.style.SUCCESS("\n🎉 Permission sistemi uğurla quruldu!")
            )
            self.stdout.write(
                'Admin paneldə "Permission İdarəetməsi" bölməsindən permissionları idarə edə bilərsiniz.'
            )

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ Xəta baş verdi: {str(e)}"))
