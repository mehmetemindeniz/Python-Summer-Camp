class Calisan():
    unvan = "Personel"
    mesai = "9 - 17"

    def __init__(self, isim, yetenekler, maas):
        self.isim = isim
        self.maas = maas
        self.gun = 3
        self.yetenekler = yetenekler
        self.gunsayisi = 0

    def calis(self):
        print(self.isim, "şuanda çalışıyor")
        self.gunsayisi += 1

    def terfi(self):
        self.maas += 200
        print("Tebrikler", self.isim, "şuanda terfi aldı. Yeni maası: ", self.maas)

    def bilgileriGoster(self):
        print("*" * 15)
        print("Çalışanın ismi: ", self.isim)
        print("Çalışanın yeteneği: ", self.yetenekler)
        print("Çalışanın maaşı: ", self.maas)
        print("Çalışanın çalıştığı gun sayısı: ", self.gunsayisi)
        print("*" * 15)
        
ahmet = Calisan("ahmet", ["python kullanır"], 1600)

ahmet.calis()
ahmet.terfi()
ahmet.calis()
print(ahmet.maas)

ahmet.bilgileriGoster()