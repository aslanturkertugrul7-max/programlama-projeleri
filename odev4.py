# Karakter listesi
karakterler = [
    {"isim": "Aragorn", "sinif": "savasci", "seviye": 15, "hp": 220, "altin": 500},
    {"isim": "Gandalf", "sinif": "buyucu", "seviye": 20, "hp": 140, "altin": 300},
    {"isim": "Legolas", "sinif": "okcu", "seviye": 12, "hp": 160, "altin": 550},
    {"isim": "Gimli", "sinif": "savasci", "seviye": 10, "hp": 200, "altin": 600},
    {"isim": "Thranduil", "sinif": "okcu", "seviye": 14, "hp": 175, "altin": 900},
    {"isim": "Saruman", "sinif": "buyucu", "seviye": 18, "hp": 130, "altin": 800}
]

# Lambda fonksiyonları
okcu_mu = lambda karakter: karakter["sinif"] == "okcu"

guclu_mu = lambda karakter: karakter["seviye"] > 10 and karakter["hp"] > 150

print("=== OKÇU KARAKTERLER ===")

for karakter in karakterler:
    if okcu_mu(karakter):
        print(karakter["isim"])

print("\n=== GÜÇLÜ KARAKTERLER ===")

for karakter in karakterler:
    if guclu_mu(karakter):
        print(karakter["isim"])

# Seviyesi 15'ten büyük karakterler
yuksek_seviye = [
    karakter["isim"]
    for karakter in karakterler
    if karakter["seviye"] > 15
]

print("\n=== SEVİYESİ 15'TEN BÜYÜK KARAKTERLER ===")
print(yuksek_seviye)

# Zengin / fakir etiketi
etiketli_karakterler = [
    (
        karakter["isim"],
        "zengin" if karakter["altin"] > 500 else "fakir"
    )
    for karakter in karakterler
]

print("\n=== KARAKTER ETİKETLERİ ===")

for karakter in etiketli_karakterler:
    print(karakter)