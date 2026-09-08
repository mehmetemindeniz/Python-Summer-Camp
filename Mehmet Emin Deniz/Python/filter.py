# map fonksiyonuna benzer iki paremetre alırü
# liste ve fonksiyon parametreleri olur
# fonksiyondan boolen değer döndürenleri listeye ekler sadece
# true döndürenleri ekler sadece

def teksayi(sayi):
    return sayi%2 == 1

liste = range(1,20)

a = list(filter(teksayi, liste))
print(a)

# gönderilen kelimeler başlık mı değil mi?
# istitle fonksiyyonu kontrol eder

def baslik(kelime):
    return kelime.istitle()

kelimeler = ["Python", "php", "Django", "c++", "Yozgat"]

b = list(filter(baslik, kelimeler))
print(b)