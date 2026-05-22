import random
import csv


def sayi_tahmin():
    """1-100 arasında sayı tahmin oyunu"""

    gizli_sayi = random.randint(1, 100)
    hak = 7

    print("\n=== SAYI TAHMİN OYUNU ===")
    print("1 ile 100 arasında bir sayı tahmin edin.")

    while hak > 0:
        try:
            tahmin = int(input(f"Kalan hak: {hak} | Tahmininiz: "))

            if tahmin == gizli_sayi:
                print("Tebrikler! Doğru tahmin ettiniz.")
                return 50

            elif tahmin < gizli_sayi:
                print("Daha büyük bir sayı girin.")

            else:
                print("Daha küçük bir sayı girin.")

            hak -= 1

        except ValueError:
            print("Hata! Lütfen sayı giriniz.")

    print(f"Hakkınız bitti. Doğru sayı: {gizli_sayi}")
    return 0


def yazi_tura():
    """Yazı tura oyunu"""

    print("\n=== YAZI TURA OYUNU ===")

    secim = input("Yazı mı Tura mı? ").lower()

    sonuc = random.choice(["yazı", "tura"])

    print("Sonuç:", sonuc)

    if secim == sonuc:
        print("Kazandınız!")
        return 20

    else:
        print("Kaybettiniz!")
        return 0


def skor_kaydet(oyuncu, oyun, puan):
    """Skorları CSV dosyasına kaydeder"""

    with open("skorlar.csv", "a", newline="", encoding="utf-8") as dosya:
        yazici = csv.writer(dosya)

        yazici.writerow([oyuncu, oyun, puan])


def skor_goster():
    """Kayıtlı skorları gösterir"""

    print("\n=== SKORLAR ===")

    try:
        with open("skorlar.csv", "r", encoding="utf-8") as dosya:
            okuyucu = csv.reader(dosya)

            for satir in okuyucu:
                print(
                    f"Oyuncu: {satir[0]} | Oyun: {satir[1]} | Puan: {satir[2]}"
                )

    except FileNotFoundError:
        print("Henüz skor kaydı bulunmamaktadır.")