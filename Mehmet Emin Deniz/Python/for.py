# for daha yetenekli bir döngüdür

diller = ["python", "C++", "PHP", "Java"]

# hepsini sırayla yazdırmak while
a = 0
b = len(diller)

while(a < b):
    print(diller[a])
    a += 1

# for kullanımı
# for x in list:  listeyi gez gezerken her adımda üzerinde bulunan elemanı x'e ata

for x in diller:
    print(x)

isim = input("isminizi giriniz:")

for harf in isim:
    print(harf)

# isim içinde Türkçe karakter var mı yok mu?

tr = "şçöğüıİĞÜŞÖÇ"

for karakter in isim:
    if karakter in tr: # karakter içerisinde tr geçiyor mu geçmiyor mu?
        print(f"türkçe karakter var: {karakter}")
        quit() 
    else:
        print("Türkçe karakter yok!")
        quit() # programdan çıkmaya yarar