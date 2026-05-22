import pandas as pd
import matplotlib.pyplot as plt


class DataPreprocessor:

    def __init__(self, dosya_yolu):
        self.__df = pd.read_csv(dosya_yolu)

    def veri_ozeti(self):
        print(self.__df.head())

    def eksik_veri_kontrolu(self):
        print(self.__df.isnull().sum())

    def eksikleri_doldur(self):
        self.__df.fillna(0, inplace=True)
        print("Eksik veriler dolduruldu")

    def sutun_sil(self, sutun_adi):
        self.__df.drop(columns=[sutun_adi], inplace=True)
        print(f"{sutun_adi} silindi")

    def dagilim_ciz(self, sutun_adi):
        self.__df[sutun_adi].hist()
        plt.show()

    def veriyi_kaydet(self, dosya_adi):
        self.__df.to_csv(dosya_adi, index=False)
        print("Dosya kaydedildi")