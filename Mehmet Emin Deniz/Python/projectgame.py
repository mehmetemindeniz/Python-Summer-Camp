# matbaa makinesi olacak
# mürekkebi ve şarjı gibi olaylar olacak
# her 20 çalışmada bir dergi ortaya çıkacak
# henüz yeni dergi çıkmadıysa yüzde kaçının tamamlandığını göstericek
# yeni dergi çıktığında ona isim verilebilecek

import time

class Makine():

    def __init__(self):
        self.devir = 0
        self.murekkep = 100
        self.sarj = 100
        self.dergiler = []

    def calis(self):
        if(self.murekkep<=0):
            print("Hata! Murekkep yetersiz!")
            time.sleep(0.1)
        elif(self.sarj<=0):
            print("Hata! Şarj yetersiz!")
            time.sleep(0.1)  
        else: # makina çalışır
            self.devir += 1
            self.murekkep -= 3
            if(self.sarj>6):
                self.sarj = 0
            else:
                self.sarj -= 6
            print("Makine çalışıyor lütfen bekleyin..")
            time.sleep(0.1)

            if(self.devir>=20):
                self.devir -= 20
                self.YeniDergi()

    def YeniDergi(self):
        print("Yeni dergi çıktı hayırlı olsun!")
        a = input("Derginin ismi ne olsun?: ")
        self.dergiler.append(a) # yeni dergi dergilere eklendi
        time.sleep(0.1)

    def sarjDoldur(self):
        if(self.sarj<100):
            self.sarj += 10
            print("Şarj dolduruldu! Mevcut şarj:", self.sarj)

    def murekkepDoldur(self):
        if(self.murekkep<100):
            self.murekkep += 10
            print("Mürekkep dolduruldu! Mevcut şarj:", self.murekkep)

    def mevcutDurum(self):
        print("MAKİNANIN MEVCUT DURUMU")  
        print("Kalan mürekkep:", self.murekkep)    
        print("Kalan şarj:", self.sarj)  
        print("Toplam çıkarılan dergi sayısı:", len(self.dergiler))

        if(len(self.dergiler)>0):
            print("Çıkarılan Dergiler:")
            for i in self.dergiler:
                print(i)

        print("Yeni çıkacak derginin %", self.devir*5, "kısmı tamamlandı!")
        time.sleep(0.1)

makine1 = Makine() # makina oluşturuldu

print("Matbaamıza Hoşgeldiniz!")
print("-"*15)

print("Makinayı çalıştırmak için -> 1")
print("Mevcut durumu öğrenmek için -> 2")
print("Makinanın şarjını doldurmak için -> 3")
print("Makinayı mürekkebini doldurmak için -> 4")
print("Kapatmak için -> 0\n")


while True:
    komut = int(input("İşlem seçiniz: "))
    if(komut == 1):
        makine1.calis()
    elif(komut == 2):
        makine1.mevcutDurum()
    elif(komut == 3):
        makine1.sarjDoldur()
    elif(komut == 4):
        makine1.murekkepDoldur()
    elif(komut == 0):
        quit()
    else:
        print("Hata!")