# dictionary - sözlükler
# aynı sözlükler gibi kelime:anlam/değer şeklinde çalışır
# keys values  - anahtar değer 

# öğrenciler ve sınav notları:

sınıf_liste = {"ahmet":75, "enes":80, "emin":80, "ayşe":60, "fatma":40}
# istediğimiz bir şeyi getirirken index yerine anahtar girilir
print(sınıf_liste["emin"])

# sıralama yoktur sıralama list ve tuple'da vardır.
print(sınıf_liste)

# eleman ekleme:
sınıf_liste ["nurcan"] = 90
print(sınıf_liste)

print(type(sınıf_liste))

# clear bütün listeyi temizler
sınıf_liste.clear()
print(sınıf_liste)

sınıf_liste = {"ahmet":75, "enes":80, "emin":80, "ayşe":60, "fatma":40}

# tek bir eleman silinecekse pop kullanılır
# pop içerisne değer girilir

sınıf_liste.pop("ayşe")
print(sınıf_liste)

# popitem() rastgele bir eleman siler

# listeleri kopyalamak için copy methodu kullanılır

yeni_liste = sınıf_liste.copy()
print(yeni_liste)