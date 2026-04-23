"""
Valyuta konvertoru - Real-time məzənnə ilə
"""

import requests
from decimal import Decimal


def get_exchange_rates():
    """Cari məzənnələri əldə et"""
    try:
        # exchangerate-api.com-dan pulsuz API
        response = requests.get(
            "https://api.exchangerate-api.com/v4/latest/USD", timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            return data.get("rates", {})
    except Exception:
        pass

    # Əgər API işləməzsə, statik məzənnələr
    return {
        "USD": 1.0,
        "EUR": 0.92,
        "GBP": 0.79,
        "TRY": 32.50,
        "RUB": 92.0,
        "AZN": 1.7,
        "CNY": 7.24,
        "JPY": 149.50,
        "AUD": 1.52,
        "CAD": 1.36,
        "KZT": 450.0,  # Qazaxıstan Tengesi
        "UZS": 12500.0,  # Özbəkistan Somu
        "KGS": 88.0,  # Qırğızıstan Somu
        "TJS": 10.8,  # Tacikistan Somonisi
    }


def convert_currency(amount, from_currency, to_currency):
    """Valyuta konvertasiyası"""
    try:
        rates = get_exchange_rates()

        if from_currency not in rates or to_currency not in rates:
            return None

        # USD-yə çevir, sonra hədəf valyutaya
        amount_in_usd = Decimal(str(amount)) / Decimal(str(rates[from_currency]))
        result = amount_in_usd * Decimal(str(rates[to_currency]))

        return float(result)
    except Exception:
        return None


# Dəstəklənən valyutalar
SUPPORTED_CURRENCIES = {
    "USD": {"name": "ABŞ Dolları", "symbol": "$", "flag": "🇺🇸"},
    "EUR": {"name": "Avro", "symbol": "€", "flag": "🇪🇺"},
    "GBP": {"name": "İngilis Funtu", "symbol": "£", "flag": "🇬🇧"},
    "TRY": {"name": "Türk Lirəsi", "symbol": "₺", "flag": "🇹🇷"},
    "RUB": {"name": "Rus Rublu", "symbol": "₽", "flag": "🇷🇺"},
    "AZN": {"name": "Azərbaycan Manatı", "symbol": "₼", "flag": "🇦🇿"},
    "KZT": {"name": "Qazaxıstan Tengesi", "symbol": "₸", "flag": "🇰🇿"},
    "UZS": {"name": "Özbəkistan Somu", "symbol": "so'm", "flag": "🇺🇿"},
    "KGS": {"name": "Qırğızıstan Somu", "symbol": "с", "flag": "🇰🇬"},
    "TJS": {"name": "Tacikistan Somonisi", "symbol": "ЅМ", "flag": "🇹🇯"},
    "CNY": {"name": "Çin Yuanı", "symbol": "¥", "flag": "🇨🇳"},
    "JPY": {"name": "Yapon Yeni", "symbol": "¥", "flag": "🇯🇵"},
    "AUD": {"name": "Avstraliya Dolları", "symbol": "A$", "flag": "🇦🇺"},
    "CAD": {"name": "Kanada Dolları", "symbol": "C$", "flag": "🇨🇦"},
}
