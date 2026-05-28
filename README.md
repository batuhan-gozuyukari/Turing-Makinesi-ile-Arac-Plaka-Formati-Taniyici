# Turing Makinesi ile Araç Plaka Formatı Tanıyıcı

Bu proje, Özdevinirler Kuramı dersi final ödevi kapsamında geliştirilmiş deterministik bir Turing Makinesi tanıyıcısıdır (Recognizer). Proje, girilen bir araç plakasının belirlenen dil kurallarına uygun olup olmadığını denetler.

## Format Kuralları (Dil Tanımı)
Makine, tam olarak 7 karakter uzunluğundaki **NNLLNNN** formatını tanımak üzere tasarlanmıştır:
* **N:** Rakam (0-9)
* **L:** Büyük Harf (A-Z)

## Tasarım Yaklaşımı
Projede girdi uzunluğu, karakter tipi ve büyük-küçük harf kontrolleri Python'ın hazır string fonksiyonları (`len()`, `isdigit()` vb.) veya klasik `if-else` blokları kullanılmadan, tamamen **q0'dan q7'ye kadar giden Turing durum geçişleri (states)** ile modellenmiştir. Kurallara uymayan bir karakter görüldüğü an makine doğrudan `RED` durumuna geçer.

## Çalıştırma
Proje Python 3 ile yazılmıştır. Terminalden çalıştırmak için:
```bash
python proje2_plaka.py
