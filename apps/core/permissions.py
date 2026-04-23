from django.contrib.auth.models import Permission, Group, User
from django.contrib.contenttypes.models import ContentType
from django.apps import apps


class PermissionManager:
    """Permission idarəetmə sistemi"""

    # Bütün app-lar və onların modelləri
    APP_MODELS = {
        "core": ["Translation", "SocialNetwork", "SiteSettings", "SEOSettings"],
        "home": ["HeroSection", "FAQ"],
        "international_education": [
            "Country",
            "University",
            "UniversityImage",
            "UniversityType",
            "AusbildungCategory",
            "AusbildungProgram",
        ],
        "study_aze": ["News", "University", "UniversityType"],
        "news": ["News"],
        "contact": ["Application"],
        "visa_documents": ["VisaInfo"],
        "work_abroad": ["WorkAbroadInfo"],
        "ai_chat": [],  # Əgər model varsa əlavə ediləcək
    }

    # Permission növləri
    PERMISSION_TYPES = ["add", "change", "delete", "view"]

    @classmethod
    def create_content_manager_group(cls):
        """Kontent Menecer qrupunu yaradır"""
        group, created = Group.objects.get_or_create(name="Kontent Menecer")

        if created:
            print("✅ 'Kontent Menecer' qrupu yaradıldı")
        else:
            print("ℹ️ 'Kontent Menecer' qrupu artıq mövcuddur")

        return group

    @classmethod
    def create_content_manager_user(
        cls,
        username="content_manager",
        email="content@bigtime.az",
        password="content123",
    ):
        """Kontent Menecer istifadəçisini yaradır"""
        try:
            user = User.objects.get(username=username)
            print(f"ℹ️ '{username}' istifadəçisi artıq mövcuddur")
        except User.DoesNotExist:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name="Kontent",
                last_name="Menecer",
                is_staff=True,  # Admin panelə giriş üçün
                is_active=True,
            )
            print(f"✅ '{username}' istifadəçisi yaradıldı")
            print(f"   Email: {email}")
            print(f"   Şifrə: {password}")

        # Kontent Menecer qrupuna əlavə et
        group = cls.create_content_manager_group()
        user.groups.add(group)
        print(f"✅ '{username}' istifadəçisi 'Kontent Menecer' qrupuna əlavə edildi")

        return user

    @classmethod
    def get_all_permissions(cls):
        """Bütün mövcud permissionları qaytarır"""
        permissions = {}

        for app_name, models in cls.APP_MODELS.items():
            permissions[app_name] = {}

            for model_name in models:
                try:
                    model = apps.get_model(app_name, model_name)
                    content_type = ContentType.objects.get_for_model(model)

                    permissions[app_name][model_name] = []

                    for perm_type in cls.PERMISSION_TYPES:
                        codename = f"{perm_type}_{model_name.lower()}"
                        try:
                            permission = Permission.objects.get(
                                content_type=content_type, codename=codename
                            )
                            permissions[app_name][model_name].append(
                                {
                                    "id": permission.id,
                                    "name": permission.name,
                                    "codename": permission.codename,
                                    "type": perm_type,
                                }
                            )
                        except Permission.DoesNotExist:
                            print(f"⚠️ Permission tapılmadı: {codename}")

                except Exception as e:
                    print(f"⚠️ Model tapılmadı: {app_name}.{model_name} - {e}")

        return permissions

    @classmethod
    def assign_permissions_to_group(cls, group_name, permission_ids):
        """Qrupa permissionlar təyin edir"""
        try:
            group = Group.objects.get(name=group_name)
            permissions = Permission.objects.filter(id__in=permission_ids)

            # Əvvəlki permissionları təmizlə
            group.permissions.clear()

            # Yeni permissionları əlavə et
            group.permissions.set(permissions)

            print(
                f"✅ '{group_name}' qrupuna {len(permissions)} permission təyin edildi"
            )
            return True

        except Group.DoesNotExist:
            print(f"❌ '{group_name}' qrupu tapılmadı")
            return False

    @classmethod
    def get_group_permissions(cls, group_name):
        """Qrupun permissionlarını qaytarır"""
        try:
            group = Group.objects.get(name=group_name)
            permissions = group.permissions.all()

            result = {}
            for permission in permissions:
                app_label = permission.content_type.app_label
                model_name = permission.content_type.model

                if app_label not in result:
                    result[app_label] = {}
                if model_name not in result[app_label]:
                    result[app_label][model_name] = []

                result[app_label][model_name].append(
                    {
                        "id": permission.id,
                        "name": permission.name,
                        "codename": permission.codename,
                    }
                )

            return result

        except Group.DoesNotExist:
            print(f"❌ '{group_name}' qrupu tapılmadı")
            return {}

    @classmethod
    def setup_default_content_manager_permissions(cls):
        """Kontent Menecer üçün default permissionlar təyin edir"""
        # Əsas kontent modelləri üçün bütün permissionlar
        content_models = [
            "core.Translation",
            "core.SocialNetwork",
            "home.HeroSection",
            "home.FAQ",
            "international_education.Country",
            "international_education.University",
            "international_education.UniversityImage",
            "international_education.AusbildungCategory",
            "international_education.AusbildungProgram",
            "study_aze.News",
            "study_aze.University",
            "news.News",
            "visa_documents.VisaInfo",
            "work_abroad.WorkAbroadInfo",
        ]

        # Yalnız view permission
        view_only_models = [
            "contact.Application",  # Müraciətləri yalnız görə bilər
        ]

        # Heç bir permission verilməyəcək
        restricted_models = [
            "core.SiteSettings",  # Sayt parametrləri
            "core.SEOSettings",  # SEO tənzimləmələri
        ]

        permission_ids = []

        # Kontent modelləri üçün bütün permissionlar
        for model_path in content_models:
            app_name, model_name = model_path.split(".")
            try:
                model = apps.get_model(app_name, model_name)
                content_type = ContentType.objects.get_for_model(model)

                for perm_type in cls.PERMISSION_TYPES:
                    codename = f"{perm_type}_{model_name.lower()}"
                    try:
                        permission = Permission.objects.get(
                            content_type=content_type, codename=codename
                        )
                        permission_ids.append(permission.id)
                    except Permission.DoesNotExist:
                        print(f"⚠️ Permission tapılmadı: {codename}")
            except Exception as e:
                print(f"⚠️ Model tapılmadı: {model_path} - {e}")

        # View-only modellər üçün yalnız view permission
        for model_path in view_only_models:
            app_name, model_name = model_path.split(".")
            try:
                model = apps.get_model(app_name, model_name)
                content_type = ContentType.objects.get_for_model(model)

                codename = f"view_{model_name.lower()}"
                try:
                    permission = Permission.objects.get(
                        content_type=content_type, codename=codename
                    )
                    permission_ids.append(permission.id)
                except Permission.DoesNotExist:
                    print(f"⚠️ Permission tapılmadı: {codename}")
            except Exception as e:
                print(f"⚠️ Model tapılmadı: {model_path} - {e}")

        # Permissionları təyin et
        cls.assign_permissions_to_group("Kontent Menecer", permission_ids)

        print(
            f"✅ Kontent Menecer üçün {len(permission_ids)} default permission təyin edildi"
        )
        print("📋 Təyin edilən permissionlar:")
        print("   - Bütün kontent modelləri: tam giriş (CRUD)")
        print("   - Müraciətlər: yalnız görüntüləmə")
        print("   - Sayt parametrləri və SEO: giriş yoxdur")
