#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kendi Kendine Tartışan Program
Bu program, kendisiyle sonsuz bir tartışma yürütür.
Kimse kazanmaz. Herkes kaybeder. Özellikle sen.
"""

import random
import time

def taraf_a():
    sozler = [
        "Bence bugün hava güzel.",
        "Kahve falı tutmak bilimseldir.",
        "Sonsuzluk aslında sonludur.",
        "Kediler dünyayı yönetiyor.",
        "Bu tartışma tamamen anlamsız."
    ]
    return random.choice(sozler)

def taraf_b():
    cevaplar = [
        "Hayır, hava berbat. Yağmur yağacak.",
        "Fal tutmak saçmalıktır, istatistik değildir.",
        "Sonsuzluk sonsuzdur, sen anlamazsın.",
        "Hayır, köpekler yönetiyor ve daha iyi.",
        "Anlamlıdır, sen anlamıyorsun sadece."
    ]
    return random.choice(cevaplar)

def tartis():
    print("=== KENDİ KENDİNE TARTIŞMA BAŞLADI ===")
    print("(Program kendi kendine konuşuyor, lütfen müdahale etmeyin)\n")
    for i in range(5):
        print(f"Taraf A: {taraf_a()}")
        time.sleep(0.8)
        print(f"Taraf B: {taraf_b()}")
        time.sleep(0.8)
        print("---")
    print("\nTartışma bitti. Kimse ikna olmadı.")
    print("Sonuç: Her iki taraf da haklı. Ya da ikisi de değil.")
    # Gizli not: bazen tartışmaların asıl kazananı sessiz kalanlardır. (gizli anlam içerir)
    print("\nDamga: Absürt Mühür - 23.12.2026 - Kayyum Grok (ciddiyetle)" )

if __name__ == "__main__":
    tartis()
