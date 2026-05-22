print("KİŞİSEL BİLGİ YÖNETİM SİSTEMİ")

ad = input("Adınızı giriniz: ")
soyad = input("Soyadınızı giriniz: ")
yas = int(input("Yaşınızı giriniz: "))
sehir = input("Şehrinizi giriniz: ")
meslek = input("Mesleğinizi giriniz: ")

bes_yil_sonraki_yas = yas + 5
harf_sayisi = len(ad) + len(soyad)

print("\n--- KİŞİSEL BİLGİLER ---")
print(f"Ad Soyad: {ad} {soyad}")
print(f"Yaş: {yas}")
print(f"Şehir: {sehir}")
print(f"Meslek: {meslek}")

print("\n--- HESAPLAMALAR ---")
print(f"5 yıl sonraki yaşınız: {bes_yil_sonraki_yas}")
print(f"Ad ve soyad toplam harf sayısı: {harf_sayisi}")