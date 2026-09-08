# map fonksiyonu sayesinde bir listedeki elemanları tek tek bir fonksiyona parametre olarak gönderebiliriz.


def kare(sayi):
    return sayi*sayi

sayilar = range(1,10)

a = list(map(kare, sayilar))
print(a)

# sayi dizisini stringe çevir
sayilar2 = [23,345,32,253,2342]

b = list(map(str,sayilar2)) # str fonksiyonu sayilar2 dizisini baştan sona gezdi
print(b, type(b))
