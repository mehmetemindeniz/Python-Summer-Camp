import sqlite3 # sql dahil eder

baglanti = sqlite3.connect("veriler.db")
# varsa bağlanır yoksa yeni oluşturur.

if(baglanti):
    print("Bağlantı başarılı")
else:
    print("Bağlantı başarısız!")

kalem = baglanti.cursor() # sql kodları göndermek için

kalem.execute('''
DELETE FROM kategoriler
WHERE kategori_no = 3
'''      
)


baglanti.commit() # sql'e göndermek için
baglanti.close() # bağlantıyı kapatmak için




