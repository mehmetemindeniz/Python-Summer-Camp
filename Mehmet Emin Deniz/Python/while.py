# loop - döngüler
# bir işlemi art arda yapmak istiyorsak kullanırız

# while döngüsü

a = 0
while(a<10):
    print(a)
    a += 1
# eğer şart olmazsa sonsuz döngüye girecektir.
# while(true) sonsuz döngü

# sayı bulma oyunu:

a = 47

while(True):
    b = int(input("sayı giriniz:"))
    if a > b :
        print("Küçük girdiniz tekrar deneyin")
    elif a < b :
        print("büyük girdiniz tekrar deneyin")
    else:
        print("tebrikler buldunuz")
        break # break kırmak demektir içinde bulunduğu döngüden komuttan çıkmasını sağlar

# continue ise devam et anlamındadır döngünün başına atar geri



