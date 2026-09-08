# kaplumbağa anlamında 
# görsel çizimler yapabilmemizi sağlar.

import turtle
# oluşturacağımız turtle'ı kalemimiz gibi düşünebiliriz.

screen = turtle.Screen()  # ekran için
screen.bgcolor("yellow") # arka plan rengini aylar



# Kalem nesnesini oluşturma
kalem = turtle.Turtle() # shape turtle ile kaplumbağa olur

# 1. 50 piksel yarıçapında tam bir daire:
kalem.circle(50)

kalem.penup() # kalemi kaldır demek
kalem.setposition(-120,0) # yerini değiştirir x de -120 px kayar
kalem.pendown() # kalemi yeniden indir
kalem.circle(50)

kalem.penup() # kalemi kaldır demek
kalem.setposition(-180,60) # yerini değiştirir x de -120 px kayar
kalem.pendown() # kalemi yeniden indir
kalem.circle(50)

kalem.penup() # kalemi kaldır demek
kalem.setposition(-60,60) # yerini değiştirir x de -120 px kayar
kalem.pendown() # kalemi yeniden indir
kalem.circle(50)

kalem.penup() # kalemi kaldır demek
kalem.setposition(60,60) # yerini değiştirir x de -120 px kayar
kalem.pendown() # kalemi yeniden indir
kalem.circle(50)

# Pencerenin kapanmasını engeller
turtle.getscreen().mainloop()
# dosya dını turtle.py yaptım ve python import turtle dediğim için
# modül olarak benim dosyamı çağırdı. 