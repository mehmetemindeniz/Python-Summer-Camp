# liste öğeleri indexleme ile ulaşılabilir.

meyve = ["elma", "armut", "muz", "çilek", "karpuz", "kavun", "portakal", "mandalina"]
print(meyve[0]) # elma
# negatif indexleme ile sondan başa doğru sayabiliriz.
print(meyve[-1]) # mandalina

# aralık indexleme ile birden fazla öğeye ulaşabiliriz.
print(meyve[2:6]) # ['muz', 'çilek', 'karpuz']
print(meyve[:6]) # ['elma', 'armut', 'muz', 'çilek', 'karpuz', 'kavun']
print(meyve[6:]) # ['portakal', 'mandalina']

# sonundan başlatmak istersek
print(meyve[-4:-1]) # ['muz', 'çilek', 'karpuz'] -4 , -3, -2, 
# [ baslangıç indexi : bitiş indexi] - bitiş indexi dahil değildir.

if "muz" in meyve:
    print("muz meyve listesinde var.")
else:
    print("muz meyve listesinde yok.")

if "kivi" in meyve:
    print("kivi meyve listesinde var.")
else:
    print("kivi meyve listesinde yok.")

# listelerde öğe değiştirme:
meyve[0] = "kivi"
print(meyve) # ['kivi', 'armut', 'muz', 'çilek', 'karpuz', 'kavun', 'portakal', 'mandalina']
meyve[-1] = "karpuz"   
print(meyve) # ['kivi', 'armut', 'muz', 'çilek', 'karpuz', 'kavun', 'portakal', 'karpuz']   

# aralık vererek birden fazla öğe değiştirebiliriz.
meyve[1:4] = ["elma", "armut", "muz"]
print(meyve) # ['kivi', 'elma', 'armut', 'muz', 'karpuz', 'kavun', 'portakal', 'karpuz']

# bir öğenin yerinme birden fazla öğe ekleyebiliriz.
meyve[1:2] = ["çilek", "karpuz"]
print(meyve) # ['kivi', 'çilek', 'karpuz', 'armut', 'muz', 'karpuz', 'kavun', 'portakal', 'karpuz']

len(meyve) # 9
print(len(meyve)) # 9

# değiştirdiğimizden daha az öğe eklersek listeden öğe silmiş oluruz.
meyve[1:4] = ["elma"]
print(meyve) # ['kivi', 'elma', 'karpuz', 'kavun', 'portakal', 'karpuz']

