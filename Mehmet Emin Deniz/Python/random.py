# pythondaki hazır modüllerden birisidir.
import random

a = random.random() # random modülü içerisinden random fonksiyonunu çağır demektir
# 0 ile 1 arasında üretir

# uniform verilen 2 parametre arasında float döndürürü
print(random.uniform(10,20))

# randint ise int sayı üretir
print(random.randint(20,50))

# randrange ise parametreleri dahil etmez aralığı alır
print(random.randrange(20,50))

# choice ise bir listeden rastgele seçer,
sayilar = [ 12,34,53,23,235,234,54,234]
print(random.choice(sayilar))

# sample ise listeden rastgele "istediğimiz kadar" seçer
print(random.sample(sayilar,3))