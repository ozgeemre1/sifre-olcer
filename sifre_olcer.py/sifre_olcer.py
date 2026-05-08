# sifre_olcer.py

import re

def sifre_guc(sifre):
    puan = 0
    sorunlar = []

    if len(sifre) >= 8:
        puan += 1
    else:
        sorunlar.append("En az 8 karakter olmalı")

    if re.search(r"[A-Z]", sifre):
        puan += 1
    else:
        sorunlar.append("Büyük harf ekle (A-Z)")

    if re.search(r"[a-z]", sifre):
        puan += 1
    else:
        sorunlar.append("Küçük harf ekle (a-z)")

    if re.search(r"[0-9]", sifre):
        puan += 1
    else:
        sorunlar.append("Rakam ekle (0-9)")

    if re.search(r"[!@#$%^&*]", sifre):
        puan += 1
    else:
        sorunlar.append("Özel karakter ekle (!@#$%)")

    seviyeler = {1: "🔴 Çok Zayıf", 2: "🟠 Zayıf", 3: "🟡 Orta", 4: "🟢 Güçlü", 5: "✅ Çok Güçlü"}
    seviye = seviyeler.get(puan, "🔴 Çok Zayıf")

    print(f"\nŞifre: {sifre}")
    print(f"Güç  : {seviye} ({puan}/5)")

    if sorunlar:
        print("İpuçları:")
        for s in sorunlar:
            print(f"  - {s}")


# --- Çalıştır ---
while True:
    sifre = input("\nŞifre gir (çıkmak için 'q'): ")
    if sifre == "q":
        break
    sifre_guc(sifre)