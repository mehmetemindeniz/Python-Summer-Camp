class Personel(): # sınıfta ortak
    print("Yeni bir sınıf oluşturuldu!")
    unvan = "Personel"
    mesai = "9 - 17"
    sirket = "Python ile Güzel Günler"

    def __init__(self, isim, maas, yetenekler, konum): # nesneye özel
        print("Yeni bir personel oluşturuldu. İsmi:", isim)
        self.isim = isim
        self.yetenekler = yetenekler
        self.maas = maas
        self.konum = konum
        self.gunsayisi = 0

    def calis(self):
        print(self.isim, "Şuanda çalışıyor. Toplamda çalıştığı gün sayısı:", self.gunsayisi)
        self.gunsayisi += 1

    def terfi(self):
        self.maas += 200
        print("Tebrikler", self.isim, "şuanda terfi aldı. Yeni maası: ", self.maas)

    def bilgileriGoster(self):
        print("*" * 15)
        print("Personelin ismi: ", self.isim)
        print("Personelin konumu: ", self.konum)
        print("Personelin yeteneği: ", self.yetenekler)
        print("Personelin maaşı: ", self.maas)
        print("Personelin çalıştığı gun sayısı: ", self.gunsayisi)
        print("*" * 15)
        
class Yonetici(Personel): # hangi sınıfı kapsıyorsa o parametre olur
    # pass # pas geç bir şey verme
    def terfi(self): # bu sayede personeller için maas miktarı fonksiyonunu 
        self.maas += 500 # yönetici için yeniden tanımladık
        print("Tebrikler", self.isim, "şuanda terfi aldı. Yeni maası: ", self.maas)
    def gezinti(self):
        print(self.isim, "isimli yönetici şube gezisine çıktı!")

    def __init__(self, isim, maas, yetenekler, konum, yonetimBecerisi): # nesneye özel
        super().__init__(isim, maas, yetenekler, konum) # bu sayede ilk
        # tanımlanan class'ı bozmamış oluruz.
        self.yonetimBecerisi = yonetimBecerisi

    def bilgileriGoster(self):
            super().bilgileriGoster()
            print("Yönetim becerisi düzeyi:", self.yonetimBecerisi)
            print("*" * 15)

    def calis(self):
        super().calis()
        self.yonetimBecerisi += 2
        print("MEvcut yönetim becerisi: ", self.yonetimBecerisi)
            
mustafa = Yonetici("Mustafa", 2000, "İyi yönetir.", "Yönetici", 20)
mustafa.terfi()
mustafa.calis()
mustafa.bilgileriGoster()
# personel de yaptığımız her şeyi mustafaya uygulayabiliriz.
# çünkü personel sınıfı yönetici sınıfını da kapsıyor.

ahmet = Personel("Ahmet", 1600, ["Python Kullanır"], "Normal Personel")
mustafa.gezinti()
# ahmet.gezinti() hata verir o fonksiyon ahmetin ait olduğu
# personel sınıfına ait bir fonksiyon değil