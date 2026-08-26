# listeleri birleştirmek için + operatörünü kullanabiliriz.
liste1 = ["elma", "armut", "muz"]
liste2 = ["çilek", "karpuz", "kavun"]
# şimdi bu iki listeyi birleştirelim.
birlesik_liste = liste1 + liste2
print(birlesik_liste) # ['elma', 'armut', 'muz', 'çilek', 'karpuz', 'kavun']

liste3 = ["çilek", "karpuz", "kavun"] + ["portakal", "mandalina"]
print(liste3) # ['çilek', 'karpuz', 'kavun', 'portakal', 'mandalina']

yeni_liste = liste1 + ["portakal", "mandalina"]
print(yeni_liste) # ['elma', 'armut', 'muz', 'portakal', 'mandalina']

# append methodunu kullanarak bir listeye öğe ekleyebiliriz.
liste1.append("portakal")
print(liste1) # ['elma', 'armut', 'muz', 'portakal']
# appen elemanı sona ekler

# belirli bir index numarasını vererek ekleme yapmak istersek ise insert() methodunu kullanabiliriz.
meyve_listesi = ["elma", "armut", "muz", "çilek", "karpuz", "kavun", "portakal", "mandalina"]
meyve_listesi.insert(2, "ananas") # 2. index numarasına ananas ekledik.
print(meyve_listesi) # ['elma', 'armut', 'ananas', 'muz', 'çilek', 'karpuz', 'kavun', 'portakal', 'mandalina']
# insert araya ekler 

# başka bir listeden gelenleri listemize eklemek için extend methodunu kullanırız 

isimler = ["ali", "ahmet", "murat"]
isimler2 = ["ayşe", "fatma", "nurcan"]

isimler.extend(isimler2)
print(isimler)

# extend ile diğer koleksiyon türlerini de ekleyebiliriz.

# list kopyalama - bir listeyi bir değişken gibi kopyalayamız.
# meyve_listesi = yeni_meyve_list gibi bir şey yapamayız.
# çünkü iki listede de aynı adresler tutulur farklı listeler olmaz. isimleri farklı aynı liste olur.

# farklı listeler olması için copy methodu kullanılır:
yeni_meyve_listesi = meyve_listesi.copy()

# kopya oluşturmanın bir diğer yolu da list methodur:
yeni_meyve_listesi2 = list(meyve_listesi)

# dilimleme slicing yöntemi:
yeni_meyve_listesi3 = meyve_listesi[:]

# iç içe geçmiş listeler varsa:
list_foo = [[1,2],[3,4]]
# böyle iç içe listeleri kopyalamada daha farklı methodlar kullanırız.
import copy # copy kütüphanesini çağırdık.
list_bar = copy.deepcopy(list_foo)
# iç içe listeler de bu şekilde kopyalanabilir.
