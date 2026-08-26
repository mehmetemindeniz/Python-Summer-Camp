# fonksiyondan geri değer döndürmek istediğimizde kullanırız.

def topla(x,y):
    z = x + y
    return z

a = int(input("sayı giriniz"))
b = int(input("sayı giriniz"))

sonuc = topla(a,b)
print(f"sonuç: ", sonuc)