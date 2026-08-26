# hata ayıklama yakalamak için kullanırız.
# muhtemel hataları yakalamaız görmemiz gerekebilir.

# while True:
sayi = input("Karesi hesaplanacak sayıyı giriniz: ")
if(sayi.isdigit()): # sayısal değer olup olmadığını kontrol eder
    print(float(sayi)**2)
else:
    print("hata!")   
# is digit sadece pozitif olanları kontrol eder.

while True:
    sayi = input("Karesi hesaplanacak sayıyı giriniz: ")
    try: # dene demektir
        print(float(sayi)**2)
    except ValueError: # except ise istisna demektir
        # exvept + hataİsmi: şeklinde kullanılır.
        print("Geçersiz sayı girdiniz.")
        break


liste = [1, 2, 3, 4] # 4 index var
# print(liste[5]) # IndentationError:

a = int(input("lütfen index giriniz: "))
try:
    print(liste[a])
except IndexError:
    print("index hatası") 
else:
    print("hata ile karışalılmadı") # bir hata çıkmazsa çalışır.
finally: # hata olsun ya da olmasın hep çalışır
    print("ben her zaman çalışırım")