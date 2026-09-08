# append fonksiyonu ile listeye eleman ekleriz
my_list = ["ahmet", "mehmet","emin"]
print(my_list)

my_list.append("Deniz")
print(my_list)

# remove ile eleman sileriz
my_list.remove("ahmet")
print(my_list)

# del ile de indexe göre de silebliriz

del (my_list[0])
print(my_list)

my_list.append("ali")
my_list.append("ayşe")

# reverse tersten yazdırır
my_list.reverse()
print(my_list)

# sort alfabetik olarak sıralar
my_list.sort()
print(my_list)

# count sayma fonksiyonudur
sayilar = [1,1,2,2,2,2,2,2,3,4]
a = sayilar.count(2)
print(f"2 sayisi adedi: {a}")


isimler = ["emin", "mehmet", "deniz", "ahmet", "ali", "ayşe", "fatma"]
print(isimler[0::2])