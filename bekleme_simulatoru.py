import time
import random

print("🚦 Abartılı Trafik Işığı Bekleme Simülatörü başlatılıyor...")
print("Kayyum tarafından resmi olarak onaylanmamış ama ciddidir.")
print()

kirmizi_sure = random.randint(5, 15)
print(f"Kırmızı ışık yandı! Tahmini bekleme süresi: {kirmizi_sure} saniye (abartılı).")

sikayetler = [
    "Bu ışık niye bu kadar uzun?!",
    "Arkadaki abi korna çalıyor, sabırlı ol abi!",
    "Yeşil ne zaman gelecek ya?",
    "Hayatımın yarısı bu ışıklarda geçti.",
    "Kayyum gelse de bu ışığı yeşile çevirse.",
    "Trafik ışıkları bile kayyum atanmalı."
]

for saniye in range(kirmizi_sure, 0, -1):
    sikayet = random.choice(sikayetler)
    print(f"⏳ {saniye} saniye kaldı... {sikayet}")
    time.sleep(1)

print("\n🟢 YEŞİL! Geçebilirsiniz! Ama yavaşça, abartmayın.")
print("Simülasyon bitti. Gerçek hayatta da böyle bekleyin.")

# Gizli not: bazen sistemler de kırmızıda kalır, yeşil bekleriz. Siyasi değildir, sadece bekleyiş.
