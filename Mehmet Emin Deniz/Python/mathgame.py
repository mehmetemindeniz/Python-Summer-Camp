import random
import time

skor = 0

while True:
    a = random.randint(1,4)
    print("Oyun Hazırlanıyor")
    print("Toplama, Çıkarma, Çarpma, Bölme")
    print("doğru cevap +3 puan yanlış cevaplar -1 puan")

    sec = (input("Oynamak istiyorsanız a'ya çıkmak istiyorsanız b'ye basısınız: "))
    if sec == "b":
        print(f"skorunuz: {skor}")
        quit()
    

    if a == 1:
        print("toplama işlemi hazırlanıyor...")
        time.sleep(2)
        s1 = random.randint(1,20)
        s2 = random.randint(1,20)
        print(f"Lütfen {s1} ile {s2} toplamını giriniz: ")
        sonuc = int(input("Tahmininiz:"))

        if sonuc == s1 + s2:
            print("Tebrikler doğru tahmin...")
            skor += 3
        else:
            print("yanlış tahmin malaasef...")
            skor -= 2

    elif a == 2:
        print("çıkarma işlemi hazırlanıyor...")
        time.sleep(2)
        s1 = random.randint(1,20)
        s2 = random.randint(1,20)
        print(f"Lütfen {s1} ile {s2} farkını giriniz: ")
        sonuc = int(input("Tahmininiz:"))

        if sonuc == s1 - s2:
            print("Tebrikler doğru tahmin...")
            skor += 3
        else:
            print("yanlış tahmin malaasef...")
            skor -= 2

    elif a == 3:
        print("çarpma işlemi hazırlanıyor...")
        time.sleep(2)
        s1 = random.randint(1,20)
        s2 = random.randint(1,20)
        print(f"Lütfen {s1} ile {s2} çarpımını giriniz: ")
        sonuc = int(input("Tahmininiz:"))

        if sonuc == s1 * s2:
            print("Tebrikler doğru tahmin...")
            skor += 3
        else:
            print("yanlış tahmin malaasef...")
            skor -= 2

    elif a == 4:
        print("bölme işlemi hazırlanıyor...")
        time.sleep(2)
        s1 = random.randint(1,20)
        s2 = random.randint(1,20)
        print(f"Lütfen {s1} ile {s2} bölümünü giriniz: ")
        sonuc = int(input("Tahmininiz:"))

        if sonuc == input(s1 / s2):
            print("Tebrikler doğru tahmin...")
            skor += 3
        else:
            print("yanlış tahmin malaasef...")
            skor -= 2