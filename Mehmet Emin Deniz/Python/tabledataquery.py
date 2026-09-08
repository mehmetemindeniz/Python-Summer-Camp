import sqlite3 # sql dahil eder

baglanti = sqlite3.connect("veriler.db")
# varsa bağlanır yoksa yeni oluşturur.

if(baglanti):
    print("Bağlantı başarılı")
else:
    print("Bağlantı başarısız!")

kalem = baglanti.cursor() # sql kodları göndermek için

# verileri getirmek güncellemek için vs.
kitaplar = kalem.execute("SELECT * FROM kitaplar") # bir nesneye atarız

# print(kitaplar.fetchall()) # bu şekilde yazdırılabilir
for kitaplar in kitaplar.fetchall(): # alt alta yazdırır
    print("Kitap Numarası: %s || Kitap İsmi: %s || Kitap Kategorisi: %s" %kitaplar)


# calisanlar = kalem.execute("SELECT * FROM calisanlar") # bir nesneye atarız
calisanlar = kalem.execute("SELECT * FROM calisanlar WHERE calisan_maas = 2000")
for calisanlar in calisanlar.fetchall():
    print("Çalışan Numarası: %s || Çalışan İsmi: %s || Maaşı: %s" %calisanlar)

baglanti.commit() # sql'e göndermek için
baglanti.close() # bağlantıyı kapatmak için




