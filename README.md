# OpenCV Dersleri

Python ve OpenCV ile görüntü işleme çalışmalarım. Temel işlemlerden nesne tespitine, plaka okumadan el hareketi tanımaya kadar konu konu ilerleyen örnekler içerir.

## Klasör Yapısı

| Klasör | Konu |
|---|---|
| `numpy_mathplotlib` | NumPy ve Matplotlib temelleri |
| `6_opencv_giris` | Resim/video okuma, gösterme, kaydetme, Android kamera bağlantısı |
| `7_opencv_cizim` | Çizim fonksiyonları, yazı yazdırma, trackbar |
| `8_temel_islemler` | Eşikleme, morfolojik işlemler, histogram, bitwise, kenar/köşe tespiti |
| `9_OpenCV_Contours_Convex_Hull_Convexity_Defects` | Kontur, convex hull, convexity defects, moment |
| `10_hough_transforms` | Hough doğru ve daire tespiti |
| `11_alistirmalar1` | Arka plan çıkarma, HSV ile nesne tespiti, şekil tespiti, göz takibi |
| `12_alistirmalar2` | Şablon eşleştirme, görüntü karşılaştırma, bulanıklık tespiti |
| `object_detection_14-18` | Haar cascade ile yüz, göz, gülümseme, vücut ve araç tespiti |
| `19_car_cascade` | Araç tespiti (cascade) |
| `20_text_reading` | Tesseract ile görüntüden metin okuma (OCR) |
| `21_plaka_okuma` | Plaka tanıma |
| `22.trafikte_arac_sayma` | Trafikte araç sayma |
| `23_hand_gesture_recognition` | El hareketi tanıma |
| `24_drawing_on_screen` | Kamera ile ekrana çizim |

Ortak görseller `images/`, videolar `videos/` klasöründedir. Script'ler proje kök dizininden çalıştırılacak şekilde göreli yol kullanır:

```
python 8_temel_islemler/thresholding.py
```

## Kurulum

```
pip install -r requirements.txt
```

`20_text_reading` ve `21_plaka_okuma` için ayrıca [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) kurulu olmalıdır.

## Not: Büyük Video Dosyaları

GitHub'ın dosya boyutu limitleri nedeniyle şu videolar repoya dahil edilmemiştir:

- `videos/line.mp4` (216 MB) — `10_hough_transforms`, `11_alistirmalar1` örneklerinde kullanılır
- `videos/car.mp4` (73 MB) — arka plan çıkarma ve araç tespiti örneklerinde kullanılır
- `videos/hsv.mp4` (27 MB) — HSV ile nesne tespiti örneğinde kullanılır

Bu örnekleri çalıştırmak için benzer bir videoyu aynı isimle ilgili klasöre koymanız yeterlidir.
