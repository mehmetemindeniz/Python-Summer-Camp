import sqlite3 # sql dahil eder

baglanti = sqlite3.connect("veriler.db")
# varsa bağlanır yoksa yeni oluşturur.

if(baglanti):
    print("Bağlantı başarılı")
else:
    print("Bağlantı başarısız!")

kalem = baglanti.cursor() # sql kodları göndermek için

kalem.execute('''
UPDATE kitaplar SET kitap_adi = "Savaş ve Barış" 
WHERE kitap_no = 1
'''            
)

kalem.execute('''
UPDATE calisanlar SET calisan_maas = 3500
WHERE calisan_no = 1
'''            
)

baglanti.commit() # sql'e göndermek için
baglanti.close() # bağlantıyı kapatmak için




