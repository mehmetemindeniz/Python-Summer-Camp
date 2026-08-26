# range aralık demektir ve for ile sıkça kullanılır.
range(0,100) # 0 ile 100 aralığı demektir
range(100) # bu da aynısı

aralık = range(21) # 0'dan 20 aralığını değişkene atadı

for i in aralık:
    print(i)

print("0 ile 100 arasındaki tüm çift sayılar:")
sayilar = range(101)
for a in sayilar:
    if a % 2 == 0:
        print(a)

# ya da 

for i in range(0,101,2):
    print(i)


# girilen şifre 4 ve 6 karakter arasında olmasını isteyelim

while True:
    sifre = input("şifre giriniz:")

    if not sifre: # boş ise anlamında
        print("şifre boş geçilemez")
    elif len(sifre) in range(4,6):
        print("paralonız kaydedilmiştir")
        break
    else:
        print("lütfen 4-6 karakterli bir parola giriniz")