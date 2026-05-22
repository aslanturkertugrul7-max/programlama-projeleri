def uzunluk_kontrol(sifre):
    """Şifrenin en az 8 karakter olup olmadığını kontrol eder."""
    return len(sifre) >= 8


def buyuk_harf_kontrol(sifre):
    """Şifrede en az 1 büyük harf olup olmadığını kontrol eder."""
    for karakter in sifre:
        if karakter.isupper():
            return True
    return False


def kucuk_harf_kontrol(sifre):
    """Şifrede en az 1 küçük harf olup olmadığını kontrol eder."""
    for karakter in sifre:
        if karakter.islower():
            return True
    return False


def rakam_kontrol(sifre):
    """Şifrede en az 1 rakam olup olmadığını kontrol eder."""
    for karakter in sifre:
        if karakter.isdigit():
            return True
    return False


def sifre_kontrol(sifre):
    """Şifrenin kurallara uygunluğunu kontrol eder ve eksikleri liste olarak döndürür."""
    eksikler = []

    if not uzunluk_kontrol(sifre):
        eksikler.append("Şifre en az 8 karakter olmalıdır.")

    if not buyuk_harf_kontrol(sifre):
        eksikler.append("Şifre en az 1 büyük harf içermelidir.")

    if not kucuk_harf_kontrol(sifre):
        eksikler.append("Şifre en az 1 küçük harf içermelidir.")

    if not rakam_kontrol(sifre):
        eksikler.append("Şifre en az 1 rakam içermelidir.")

    return eksikler


sifre = input("Şifrenizi giriniz: ")

eksikler = sifre_kontrol(sifre)

if len(eksikler) == 0:
    print("Şifre Geçerli")
else:
    print("Geçerli Değil")
    print("Eksik kurallar:")

    for eksik in eksikler:
        print("-", eksik)