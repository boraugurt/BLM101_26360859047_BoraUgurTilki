# Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bit Maskeleme Paneli)


## 1. Öğrenci Bilgileri

- Ad Soyad: Bora Uğur Tilki
- Öğrenci Numarası: 26360859047
- Üniversite: Bursa Teknik Üniversitesi
- Bölüm: Bilgisayar Mühendisliği
- Ders: BLM101 - Bilgisayar Mühendisliğine Giriş

## 2. Projenin Amacı
Projede sekiz farklı özelliğin bit maskeleme işlemleriyle açılıp kapanma mekanizması yazıldı ve bütün bit kombinasyonları test edildi. Sekiz özelliğin açık veya kapalı olma durumunu tek bir tam sayının en düşük sekiz bitinde sakladık. AND, OR, XOR, NOT ve sola kaydırma işlemleri kullanılarak diğer bitlerin değerleri değiştirilmeden istenilen bit üzerinde işlem yapılması sağlandı. Böylece teorik olarak öğrenilen bit maskeleme tekniğinin Python programlama dilinde nasıl uygulanabileceği gösterildi.

## 3. Kurulum ve Çalıştırma

Proje Python 3.14.7 sürümü kullanılarak geliştirilmiştir.
Herhangi bir harici kütüphaneye ihtiyaç duyulmamaktadır.

Programı çalıştırmak için proje dosyaları indirildikten sonra
terminal üzerinden projenin ana dizinine gidilir ve aşağıdaki
komut çalıştırılır:

```bash
python src/proje.py
```

## 4. Projenin Mimarisi ve Çalışma Mantığı
Başlangıçta bit = 0 ile tüm özellikleri kapalı kabul ettik. ozellik listesinde sekiz özelliği 0’dan 7’ye kadar numaralandırdık. Her menü seçeneği için ilgili fonksiyonu çağırdık. while True döngüsüyle her işlemden sonra menüyü yeniden gösterdik. Kullanıcı 5’i seçtiğinde break ile döngüden çıktık.

## 5. Fonksiyonlar ve Görevleri

### 5.1 menu()
Bu fonksiyon ile kullanıcıya durumları görme, özellik açma, özellik kapatma, özellik tersine çevirme ve programdan çıkış seçenekleri gösterildi.

### 5.2 bitgoster(bit)
Bu fonksiyonda "08b" ile bit değerini ikilik sisteme çevirdik ve 8 basamaklı olması için gerektiğinde başına sıfırlar ekledik. For döngüsü ile bitleri ayrı ayrı kutucuklar içerisine aldık. end="" kullanmamızın sebebi ise bitlerin alt alta değil yan yana yazdırılmasını sağlamaktır.

### 5.3 durumgor(bit)
Bu fonksiyonda ise kullanıcının hangi özelliklerinin açık veya kapalı olduğunu gösterdik. Bit numaraları sağdan başladığı için ikilik sistemdeki ifadeyi "[::-1]" ile ters çevirdik. Sonrasında "zip" ile özellikleri karşılık gelen bitlerle eşleştirdik ve "dict" ile sözlüğe dönüştürdük. Biti 1 olan özellikleri açık, 0 olan özellikleri ise kapalı olarak yazdırdık.

### 5.4 ozellikac(bit)
Bu fonksiyonda kullanıcının açmak istediği özelliğin numarasını aldık. 1 sayısını alınan sayı kadar sola kaydırarak bir maske oluşturduk. Oluşturduğumuz maske ile mevcut bit değerini OR işlemine sokarak diğer bitleri değiştirmeden istediğimiz biti 1 yaptık. Sonrasında güncellenen bit değerini "return" ile ana programa gönderdik.

### 5.5 ozellikkapa(bit)
Bu fonksiyonda ise kullanıcının kapatmak istediği özelliğin numarasını aldık. 1 sayısını alınan sayı kadar sola kaydırarak bir maske oluşturduk ve NOT işlemiyle maskenin bitlerini tersine çevirdik. Sonrasında AND işlemi yaparak diğer bitleri değiştirmeden istediğimiz biti 0 yaptık. Güncellenen bit değerini "return" ile ana programa gönderdik.

### 5.6 terscevir(bit)
Bu fonksiyonda kullanıcının tersine çevirmek istediği özelliğin numarasını aldık. 1 sayısını alınan sayı kadar sola kaydırarak bir maske oluşturduk. XOR işlemi sayesinde diğer bitleri değiştirmeden istediğimiz bitin değeri 1 ise 0, 0 ise 1 yaptık. Sonrasında güncellenen bit değerini "return" ile ana programa gönderdik.
