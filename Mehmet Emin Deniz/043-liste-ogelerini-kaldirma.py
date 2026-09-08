meyveler = ["elma", "armut", "muz", "çilek", "karpuz", "kavun", "portakal", "mandalina"]

# remove ile değere göre silme
meyveler.remove("elma")
print(meyveler)

# pop ile son öğeyi çıkarma
sonuc = meyveler.pop()
print(sonuc)
print(meyveler)

# Birden fazla eleman eklemek için append yerine extend kullanılır
meyveler.extend(["elma", "kiraz", "incir", "erik"])

# İndekse göre silmek için del kullanılır (remove(3) satırı kaldırıldı)
del meyveler[3]
print(meyveler)

# python kendisine ait bir del methodu da kendi içinde bulundurur
del meyveler[3]
# del ile tüm listeyi de silebiliriz.

# clear methodu listeyi boşaltmak için kullanırız
# meyveler.clear()

# index methodu belirtilen öğeye ait ilk indexi verir
print(meyveler.index("kiraz"))

# count methodu ise bir öğenin listede kaç kez geçtiğini verir
sayilar = [1,1,2,2,3,3,3,3,3,4,4]
print(sayilar.count(3))




