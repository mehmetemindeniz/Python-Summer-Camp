from functools import reduce

# ilk iki elemanı alır çıkan sonucu 3. eleman yapar

def faktoriyel(sayi1, sayi2):
    return sayi1 * sayi2

sayilar = [1,2,3,4,5,6]

a = reduce(faktoriyel, sayilar)
print(a)