# sınıf tanımlama 
class Calisan():
    unvan = "Personel"
    mesai = "9 - 17"
    # yetenekler = [] # tüm nesnelere aynısını verir
# bu kısım programın en başında çalıştırılır.
# sınıfın bütün nesneleri için ortak şeyler buraya yazılır.

    def __init__(self): # burası o sınıftan bir nesne oluşturulduğunda çalışır 
        self.maas = 1000
        self.gun = 3
        self.yetenekler = []
        self.gunsayisi = 0
    # sınıfın nesnelerinin değişebilir özellikleri buraya yazılır.

    def calis(self):
        self.gunsayisi += 1

    def terfi(self):
        self.maas += 200



ahmet = Calisan() # ahmet artık Calisan() sınıfına ait bir nesnedir.

ahmet.yetenekler.append("Python Kullanır")
print(ahmet.yetenekler)

mehmet = Calisan() # yeniden çalışır bu sayede boş olur
print(mehmet.yetenekler) 

ahmet.maas = 1500
print(ahmet.maas) # 1500

ahmet.terfi() # +200
ahmet.terfi() # +200

print(ahmet.maas)  # 1900

