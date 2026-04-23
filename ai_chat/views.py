import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods


@csrf_exempt
@require_http_methods(["POST"])
def chat_api(request):
    """AI Chat API endpoint"""
    try:
        data = json.loads(request.body)
        user_message = data.get("message", "")
        chat_history = data.get("history", [])

        if not user_message:
            return JsonResponse({"success": False, "error": "Mesaj boşdur"})

        # BIG TIME Education haqqında kontekst
        context = """
        Sən BIG TIME Education şirkətinin AI köməkçisisən. Bu şirkət haqqında məlumatlar:
        
        BIG TIME Education - Azərbaycanda təhsil sahəsində xidmət göstərən aparıcı şirkətdir.
        
        Xidmətlər:
        1. Beynəlxalq Təhsil:
           - Rusiyada təhsil (500+ tələbə, 50+ universitet, 15+ ixtisas sahəsi)
           - Türkiyədə təhsil
           - İtaliyada təhsil  
           - Almaniyada təhsil və Ausbildung proqramları
        
        2. Ausbildung Proqramları:
           - IT və Texnologiya (€1200-1500/ay maaş)
           - Mühəndislik (€1100-1400/ay)
           - Səhiyyə (€1000-1300/ay)
           - Biznes və İdarəetmə (€950-1250/ay)
           - Turizm və Qonaqpərvərlik (€850-1150/ay)
           - Logistika (€900-1200/ay)
        
        3. Xaricdə İş İmkanları
        4. Viza və Sənədləşmə xidmətləri
        5. Azərbaycanda Təhsil məsləhətləri
        
        Qəbul şərtləri:
        - Yaş: 16-25 yaş arası (bəzi hallarda 30-a qədər)
        - Təhsil: Orta məktəb diplomu (11 sinif)
        - Dil: Müvafiq ölkənin dili (məs. Alman dili A2-B1 səviyyəsi Ausbildung üçün)
        
        Əlaqə məlumatları:
        - WhatsApp: +994501234567
        - Ünvan: Bakı şəhəri
        
        Sən həmişə dostcasına, peşəkar və faydalı cavablar verirsən. Azərbaycan dilində danışırsan.
        """

        # Sadə AI cavab sistemi (Claude API əvəzinə)
        ai_response = generate_ai_response(user_message, context, chat_history)

        return JsonResponse({"success": True, "response": ai_response})

    except Exception as e:
        return JsonResponse({"success": False, "error": "Xəta baş verdi"})


def generate_ai_response(user_message, context, history):
    """Sadə AI cavab generatoru"""
    message_lower = user_message.lower()

    # Salam cavabları
    if any(word in message_lower for word in ["salam", "hello", "hi", "necəsən"]):
        return "Salam! Mən BIG TIME Education AI köməkçisiyəm. Təhsil xidmətlərimiz haqqında sizə necə kömək edə bilərəm? 😊"

    # Rusiya təhsili
    elif any(
        word in message_lower for word in ["rusiya", "rusiyada", "moskva", "petersburg"]
    ):
        return """🇷🇺 Rusiyada təhsil haqqında:

• 500+ tələbəmiz uğurla təhsil alır
• 50+ universitet ilə əməkdaşlığımız var
• 15+ ixtisas sahəsində təhsil imkanı
• Dövlət və özəl universitetlər
• Tibb, mühendislik, iqtisadiyyat və digər sahələr

Ətraflı məlumat üçün WhatsApp: +994501234567"""

    # Ausbildung
    elif any(
        word in message_lower
        for word in ["ausbildung", "almaniya", "almanya", "germany"]
    ):
        return """🇩🇪 Almaniyada Ausbildung:

• 350+ müxtəlif proqram
• Təhsil müddətində maaş: €850-1500
• Müddət: 2-3.5 il
• Populyar sahələr:
  - IT və Texnologiya (€1200-1500/ay)
  - Mühəndislik (€1100-1400/ay)
  - Səhiyyə (€1000-1300/ay)

Qəbul şərtləri: 16-25 yaş, orta məktəb diplomu, Alman dili A2-B1"""

    # Qəbul şərtləri
    elif any(word in message_lower for word in ["qəbul", "şərt", "tələb", "sənəd"]):
        return """📋 Qəbul şərtləri:

• Yaş: 16-25 yaş arası
• Təhsil: Orta məktəb diplomu (11 sinif)
• Dil bilikləri (ölkəyə görə):
  - Rusiya: Rus dili
  - Almaniya: Alman dili A2-B1
  - Türkiyə: Türk dili
• Motivasiya məktubu
• Tibbi arayış
• Pasport

Sənədləşmədə sizə tam dəstək veririk! 📞 +994501234567"""

    # Xidmətlər
    elif any(word in message_lower for word in ["xidmət", "nə", "hansı", "service"]):
        return """🎓 BIG TIME Education xidmətləri:

1️⃣ Beynəlxalq Təhsil:
   • Rusiya, Türkiyə, İtaliya, Almaniya

2️⃣ Ausbildung Proqramları:
   • Almaniyada peşə təhsili

3️⃣ Xaricdə İş İmkanları

4️⃣ Viza və Sənədləşmə

5️⃣ Azərbaycanda Təhsil məsləhətləri

Hansı sahə sizə maraqlıdır?"""

    # Əlaqə
    elif any(
        word in message_lower for word in ["əlaqə", "telefon", "whatsapp", "contact"]
    ):
        return """📞 Bizimlə əlaqə:

• WhatsApp: +994501234567
• Ünvan: Bakı şəhəri
• Sayt: bigtimeeducation.com

İş saatları: Bazar ertəsi - Cümə, 09:00-18:00

Hər hansı sualınız varsa, WhatsApp-dan yaza bilərsiniz! 💬"""

    # Qiymət/ödəniş
    elif any(
        word in message_lower for word in ["qiymət", "ödəniş", "pul", "cost", "price"]
    ):
        return """💰 Qiymət məlumatları:

Xidmət haqqları ölkə və proqrama görə dəyişir:
• Rusiya: Konsultasiya pulsuz
• Ausbildung: Tam dəstək paketi
• Viza xidmətləri: Fərdi qiymətləndirmə

Dəqiq qiymət üçün WhatsApp-dan yazın: +994501234567
Pulsuz konsultasiya alın! 🆓"""

    # Təşəkkür
    elif any(
        word in message_lower for word in ["təşəkkür", "sağol", "thanks", "thank you"]
    ):
        return "Rica edirəm! Başqa sualınız varsa, mənə yaza bilərsiniz. Uğurlar! 🌟"

    # Ümumi cavab
    else:
        return """Sualınızı tam başa düşmədim. Aşağıdakı mövzularda sizə kömək edə bilərəm:

🎓 Beynəlxalq təhsil (Rusiya, Türkiyə, İtaliya, Almaniya)
🔧 Ausbildung proqramları
💼 Xaricdə iş imkanları
📋 Viza və sənədləşmə
📞 Əlaqə məlumatları

Daha dəqiq sual verə bilərsinizmi? Və ya WhatsApp-dan yazın: +994501234567"""


def get_claude_response(message, context, history):
    """Claude AI API ilə əlaqə (gələcəkdə istifadə üçün)"""
    # Bu funksiya Claude API key olduqda istifadə ediləcək
    # Hazırda sadə cavab sistemi istifadə edirik
    pass
