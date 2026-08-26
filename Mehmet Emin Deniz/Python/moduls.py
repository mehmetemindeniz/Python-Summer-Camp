# değişken ile bir veri tutuyorduk
# fonksiyonlar da ise değişkenlerle işlem yapıyorduk
# modül de ise birden fazla fonksiyonu bir modülde tutuyoruz.
# C'deki kütüphane oluşturma gibi

import tryModul # kendi oluşturduğum modülü import etmiş olduk.

print(tryModul.isim, tryModul.yas, tryModul.bolum)

# değişken ya da fonksiyon çağırabiliriz

# sadece belli bir şeyi import etmek istersek from ile çağırırız

from tryModul import selam # modülden sadece seçileni çağırır
tryModul.selam()