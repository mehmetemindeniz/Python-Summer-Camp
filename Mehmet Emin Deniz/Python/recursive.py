# öz yinelemeli fonksiyonlar kendi kendilerini çağırırlar

# faktoriyel hesaplama

def faktoriyel(x):
    if x >= 0:
        if x == 1 or x == 0:
            return 1
        else:
            return x * faktoriyel(x-1)

sayi = int(input("faktoriyeli hesaplanacak sayı giriniz: "))

sonuc = faktoriyel(sayi)
print(f"sonuc: ", sonuc)