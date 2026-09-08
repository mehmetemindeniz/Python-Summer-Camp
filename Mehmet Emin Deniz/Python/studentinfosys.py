# Öğrenci Bilgi Sistemi

# yeni öğrenci ekleyebilecek
# öğrenci ders notlarını ekleyebilecek
# öğrencilerin devamsızlıklarını gösterecek.
# bu verilere erişebileceğiz.

import sqlite3

baglanti = sqlite3.connect("ogrenciBilgi.db")

kalem = baglanti.cursor()


baglanti.commit()
baglanti.close()
