import sqlite3 # sql dahil eder

baglanti = sqlite3.connect("veriler.db")
# varsa bağlanır yoksa yeni oluşturur.

if(baglanti):
    print("Bağlantı başarılı")
else:
    print("Bağlantı başarısız!")

kalem = baglanti.cursor() # sql kodları göndermek için

# execute çalıştır demektir:
kalem.execute('''
CREATE TABLE kategoriler(
kategori_no INTEGER PRIMARY KEY,
kategori_adi VARCHAR(50)
)
''')

kalem.execute('''
CREATE TABLE calisanlar(
calisan_no INTEGER PRIMARY KEY,
calisan_adi VARCHAR(50),
calisan_maas INTEGER(5)
)
''')

kalem.execute('''
INSERT INTO kitaplar(kitap_adi, kitap_kategori)
VALUES ("Suç ve Ceza", 1)
''')

kalem.execute('''
INSERT INTO kategoriler(kategori_adi)
VALUES ("Kişisel Gelişim")
''')

kalem.execute('''
INSERT INTO calisanlar(calisan_adi, calisan_maas)
VALUES ("Mehmet Emin", 2600)
''')


baglanti.commit() # sql'e göndermek için
baglanti.close() # bağlantıyı kapatmak için




