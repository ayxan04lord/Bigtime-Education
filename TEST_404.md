# Custom Error Səhifələri Test

## 404 Səhifəsini test etmək üçün:

1. Mövcud olmayan bir URL-ə daxil ol, məsələn:
   - http://localhost:8000/movcud-olmayan-sehife
   - http://localhost:8000/test123
   - http://localhost:8000/random-url

2. Gözəl dizaynlı 404 səhifəsi görünəcək:
   - Animasiyalı axtarış ikonu
   - "Səhifə Tapılmadı" başlığı
   - Faydalı linklər (Ana səhifə, Universitetlər, Əlaqə)
   - "Geri Qayıt" düyməsi

## 500 Səhifəsini test etmək üçün:

500 səhifəsi yalnız real server xətası zamanı görünür. Test etmək üçün:

1. Bir view-da məqsədli xəta yarat
2. Və ya DEBUG=False et və xəta yaradacaq bir əməliyyat et

## Xüsusiyyətlər:

✅ Gözəl gradient dizayn
✅ Animasiyalı ikonlar
✅ Faydalı naviqasiya linkləri
✅ Responsive dizayn
✅ Çoxdilli dəstək (404 üçün)
✅ Əlaqə məlumatları (500 üçün)
✅ Heç bir endpoint və ya texniki məlumat göstərilmir

## Təhlükəsizlik:

❌ Artıq Django-nun default 404 səhifəsi görünməyəcək
❌ URL pattern-lər və endpoint-lər gizli qalacaq
✅ İstifadəçi dostu mesajlar
✅ Professional görünüş
