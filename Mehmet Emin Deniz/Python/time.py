# zamanla ilgili işlemler yaparken kullanırız.
import time

print(time.time()) # başlangıç zamanında bu zamana kadar geçen saniye

print(time.gmtime()) # şuanki tarihi verir

print(time.gmtime(0)) # ilk milat kabul edilen tarihi verir.

print(time.localtime()) # yerel zamanı verir TR saati

print(time.asctime()) # daha düzgün bir görünüm sunar

print(time.strftime("%c"))

'''
%a hafta gününün kısa adını

    %A hafta gününün tam adını

    %b ayın kısa adı

    %B ayın tam adı

    %c tam tarih ve saat bilgisi

    %d sayı değeri olarak gün

    %m sayı değeri olarak ay

    %y yılın son iki rakamı

    %Y yılın dört haneli halini

    %x tam tarih bilgisi

    %X tam saat bilgisi

Python strftime() Örnek Kullanımı:
'''
from datetime import datetime
simdi = datetime.now()
print(simdi.strftime("%d/%m/%Y %X"))  # Örnek: 24/08/2026 23:02:14
print(simdi.strftime("%A, %B"))       # Gün ve ay ismi

# ------------------------
print("başla")
time.sleep(2) # 2 saniye bekletir
print("başla")
time.sleep(2) # 2 saniye bekletir
print("başla")
time.sleep(2) # 2 saniye bekletir
print("başla")
time.sleep(2) # 2 saniye bekletir