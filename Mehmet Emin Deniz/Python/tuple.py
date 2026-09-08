# tuple - demet veri türü
# tuple'lar normal parantezlerle oluşturulur.

liste = ("mehmet", "emin", "deniz", "21")
print(type(liste))

# tuple'ın listeden farkı değiştirilememesidir.

# tuplpe list'e list tuple'a dönüştürülebilir
liste = list(liste)
print(type(liste))

liste.append("fatih")

liste = tuple(liste)
print(type(liste))