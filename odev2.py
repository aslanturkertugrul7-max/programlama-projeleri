print("MARKET STOK TAKİP PROGRAMI")

urunler = []

for i in range(3):
    print(f"\n{i + 1}. ürün bilgileri")

    ad = input("Ürün adı: ")
    fiyat = float(input("Ürün fiyatı: "))
    stok = int(input("Ürün stok sayısı: "))

    urun = {
        "ad": ad,
        "fiyat": fiyat,
        "stok": stok
    }

    urunler.append(urun)

toplam_deger = 0

print("\n--- ÜRÜN LİSTESİ ---")

for urun in urunler:
    urun_degeri = urun["fiyat"] * urun["stok"]
    toplam_deger += urun_degeri

    print(f"Ürün Adı: {urun['ad']}")
    print(f"Fiyat: {urun['fiyat']} TL")
    print(f"Stok: {urun['stok']}")
    print(f"Stok Değeri: {urun_degeri} TL")

    if urun["stok"] < 5:
        print("Kritik stok uyarısı!")

    print("--------------------")

print(f"\nToplam stok değeri: {toplam_deger} TL")