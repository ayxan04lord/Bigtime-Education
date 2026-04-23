"""
Dil dəstəyi üçün middleware
"""

from django.utils import translation
from django.conf import settings
from django.urls import resolve
from django.http import HttpResponseRedirect


class LanguageMiddleware:
    """
    URL-dən dil parametrini qəbul edən və session-da saxlayan middleware
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # URL-dən dil parametrini yoxla
        language = request.GET.get("lang")

        if language and language in ["az", "en", "ru"]:
            # Session-da saxla
            request.session["django_language"] = language
            # Django-nun dil sistemini aktivləşdir
            translation.activate(language)
            request.LANGUAGE_CODE = language
        else:
            # Session-dan dili oxu
            language = request.session.get("django_language", "az")
            translation.activate(language)
            request.LANGUAGE_CODE = language

        response = self.get_response(request)
        return response


class URLLanguageMiddleware:
    """
    URL path-indən dil kodunu çıxaran middleware (/en/about/, /ru/news/ kimi)
    i18n_patterns ilə uyğun işləyir
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # URL path-indən dil kodunu çıxar
        path_parts = request.path.strip("/").split("/")

        if path_parts and path_parts[0] in ["en", "ru"]:
            language = path_parts[0]
            # Session-da saxla
            request.session["django_language"] = language
            # Django-nun dil sistemini aktivləşdir
            translation.activate(language)
            request.LANGUAGE_CODE = language
        else:
            # Default dil (az)
            language = request.session.get("django_language", "az")
            translation.activate(language)
            request.LANGUAGE_CODE = language

        response = self.get_response(request)
        return response
