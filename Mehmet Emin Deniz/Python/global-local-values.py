# değişkenler tanımlı oldukları blok içerisinde tanımlıdır.
# parent child yapısı şeklinde değer alır.

# fonksiyon içerisnde tanımlanan değişkenler fonksiyon içinde geçerlidir

# her yerde geçerli olması için global komutu kullanılır

def deneme():
    global x
    x = 5
    print(x)

deneme()
print(x) 
