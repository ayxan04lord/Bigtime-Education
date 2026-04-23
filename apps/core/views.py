import os
import uuid
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from django.shortcuts import render


def custom_404(request, exception=None):
    """Custom 404 error handler"""
    return render(request, "404.html", status=404)


def custom_500(request):
    """Custom 500 error handler"""
    return render(request, "500.html", status=500)


@csrf_exempt
@require_http_methods(["POST"])
def tinymce_upload(request):
    """TinyMCE şəkil yükləmə view-u"""
    try:
        if "file" not in request.FILES:
            return JsonResponse({"error": "Fayl tapılmadı"}, status=400)

        file = request.FILES["file"]

        # Fayl növünü yoxla
        allowed_extensions = [".jpg", ".jpeg", ".png", ".gif", ".webp"]
        file_extension = os.path.splitext(file.name)[1].lower()

        if file_extension not in allowed_extensions:
            return JsonResponse(
                {"error": "Yalnız şəkil faylları qəbul edilir"}, status=400
            )

        # Fayl ölçüsünü yoxla (5MB maksimum)
        if file.size > 5 * 1024 * 1024:  # 5MB
            return JsonResponse(
                {"error": "Fayl ölçüsü 5MB-dan böyük ola bilməz"}, status=400
            )

        # Unikal fayl adı yarat
        unique_filename = f"{uuid.uuid4().hex}{file_extension}"

        # Faylı tinymce qovluğuna yüklə
        file_path = f"tinymce/{unique_filename}"

        # Faylı saxla
        saved_path = default_storage.save(file_path, ContentFile(file.read()))

        # URL-i qaytar
        file_url = default_storage.url(saved_path)

        return JsonResponse({"location": file_url, "success": True})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


from django.http import JsonResponse
from .currency_converter import (
    convert_currency,
    get_exchange_rates,
    SUPPORTED_CURRENCIES,
)


def currency_converter(request):
    """Valyuta konvertoru səhifəsi"""
    context = {
        "page_title": "Valyuta Konvertoru",
        "meta_description": "Real-time valyuta konvertoru - USD, EUR, GBP, TRY, AZN və digər valyutalar",
        "currencies": SUPPORTED_CURRENCIES,
    }
    return render(request, "pages/currency_converter.html", context)


def currency_convert_api(request):
    """AJAX API - valyuta konvertasiyası"""
    if request.method == "GET":
        amount = request.GET.get("amount", 1)
        from_currency = request.GET.get("from", "USD")
        to_currency = request.GET.get("to", "AZN")

        try:
            amount = float(amount)
            result = convert_currency(amount, from_currency, to_currency)

            if result is not None:
                return JsonResponse(
                    {
                        "success": True,
                        "result": round(result, 2),
                        "amount": amount,
                        "from": from_currency,
                        "to": to_currency,
                    }
                )
            else:
                return JsonResponse(
                    {"success": False, "error": "Konvertasiya uğursuz oldu"}, status=400
                )
        except ValueError:
            return JsonResponse(
                {"success": False, "error": "Yanlış məbləğ"}, status=400
            )

    return JsonResponse({"success": False, "error": "Yalnız GET sorğusu"}, status=405)


def currency_rates_api(request):
    """AJAX API - cari məzənnələr"""
    rates = get_exchange_rates()
    return JsonResponse(
        {"success": True, "rates": rates, "currencies": SUPPORTED_CURRENCIES}
    )
