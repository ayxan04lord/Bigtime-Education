from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import ensure_csrf_cookie
import json
from apps.core.models import SiteSettings, Translation
from apps.core.utils import get_current_language_code
from apps.home.models import FAQ
from .models import Application


@ensure_csrf_cookie
def index(request):
    """Əlaqə səhifəsi view"""

    # Cari dili əldə et
    current_language = get_current_language_code()

    try:
        site_settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        site_settings = None

    # Aktiv FAQ-ları gətir
    faqs = FAQ.objects.filter(is_active=True)[:8]  # İlk 8 FAQ

    context = {
        "page_title": Translation.get_translation(
            "page_title_contact", current_language, "Əlaqə"
        ),
        "meta_description": "BIG TIME Education ilə əlaqə saxlayın. Ünvan, telefon, email və əlaqə formu. Bakı ofisimizə yaxınlaşın və ya onlayn müraciət edin.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_contact", current_language, "Əlaqə"
                ),
                "url": None,
            }
        ],
        "site_settings": site_settings,
        "faqs": faqs,
    }
    return render(request, "pages/contact/index.html", context)


@method_decorator(csrf_exempt, name="dispatch")
class ApplicationSubmitView(View):
    """Müraciət formu göndərmə view"""

    def post(self, request):
        try:
            # Check if it's JSON or form data
            if request.content_type == "application/json":
                data = json.loads(request.body)
            else:
                data = request.POST

            # Məcburi sahələri yoxla
            required_fields = ["fullname", "phone", "email"]
            for field in required_fields:
                if not data.get(field):
                    return JsonResponse(
                        {"success": False, "message": f"{field} sahəsi məcburidir"},
                        status=400,
                    )

            # Müraciəti yarat
            application = Application.objects.create(
                full_name=data["fullname"].strip(),
                phone=data["phone"].strip(),
                email=data["email"].strip().lower(),
            )

            return JsonResponse(
                {
                    "success": True,
                    "message": "Müraciətiniz uğurla göndərildi! Tezliklə sizinlə əlaqə saxlayacağıq.",
                    "application_id": application.id,
                }
            )

        except json.JSONDecodeError:
            return JsonResponse(
                {"success": False, "message": "Yanlış məlumat formatı"}, status=400
            )

        except Exception as e:
            return JsonResponse(
                {
                    "success": False,
                    "message": "Xəta baş verdi. Zəhmət olmasa yenidən cəhd edin.",
                },
                status=500,
            )

    def get(self, request):
        return JsonResponse(
            {"success": False, "message": "Yalnız POST metodu dəstəklənir"}, status=405
        )
