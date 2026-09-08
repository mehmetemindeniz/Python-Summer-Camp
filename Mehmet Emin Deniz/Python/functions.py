# aynı kodları tekrar yaptırmak isterse bunu fonksiyonla yapabiliriz
# işlemleri kolaylaştırır
# adı vardır parantez yer alır parametre girmek için
# birden fazla parametre alabilir
# print vs. gibi komutlar da fonksiyondur.

# kendi fonksiyonumuzu tanımlama

def selamVer(): # def ile tanımlanır
    print("Selam Millet!")

selamVer() # çağırırken adı ile çağırırız 

def kullanıcıbilgi(isim,soyisim,sehir,meslek):
    print("isminiz:" + isim + "\nsoyisim:" + soyisim + "\nsehir:" + sehir +"\nmeslek:" + meslek)

print("-" * 30)
kullanıcıbilgi("emin", "deniz","maraş","yazılımcı")
print("-" * 30)

isim = input("isim giriniz")
soyisim = input("soyisim giriniz")
sehir = input("şehir giriniz")
meslek = input("meslek giriniz")

print("-" * 30)
kullanıcıbilgi(isim, soyisim, sehir, meslek)
print("-" * 30)