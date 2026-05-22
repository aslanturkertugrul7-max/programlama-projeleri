from abc import ABC, abstractmethod


# Parent Class
class Arac(ABC):

    def __init__(self, plaka, marka, model, musait=True):
        self.plaka = plaka
        self.marka = marka
        self.model = model
        self.musait = musait

    @abstractmethod
    def gunluk_ucret(self):
        pass

    def kirala(self):
        if self.musait:
            self.musait = False
            print(f"{self.plaka} plakalı araç kiralandı.")
        else:
            print("Araç zaten kiralanmış.")

    def bilgileri_goster(self):
        durum = "Müsait" if self.musait else "Kiralanmış"

        print(f"""
Plaka : {self.plaka}
Marka : {self.marka}
Model : {self.model}
Durum : {durum}
Günlük Ücret : {self.gunluk_ucret()} TL
""")


# Binek Araç
class Binek(Arac):

    def __init__(self, plaka, marka, model, musait=True):
        super().__init__(plaka, marka, model, musait)

    def gunluk_ucret(self):
        return 1000


# Ticari Araç
class Ticari(Arac):

    def __init__(self, plaka, marka, model, musait=True):
        super().__init__(plaka, marka, model, musait)

    def gunluk_ucret(self):
        return 1500


# Lüks Araç
class Lux(Arac):

    def __init__(self, plaka, marka, model, musait=True):
        super().__init__(plaka, marka, model, musait)

    def gunluk_ucret(self):
        return 3000