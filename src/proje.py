#Bit'i 0 olarak almamızın sebebi başlangıçta tüm özellikleri kapalı olarak almaktır.
bit=0
#Burada daha sonradan özellikleri kullanıcıya göstermek için öncesinde bir özellik listesi tanımladık.
ozellik=["0-Güç","1-Wi-Fi","2-Bluetooth","3-Kamera","4-Uçak Modu","5-Mobil Veri","6-Pil Tasarrufu","7-Ses Seviyesi"]
#Bu fonksiyonda döngülerle menünün kodunu sürekli yazmamak için menüyü çıkartacak bir fonksiyon oluşturduk.
def menu():
    print("1- Durumları Gör")
    print("2- Bir Özelliği Aç")
    print("3- Bir Özelliği Kapat")
    print("4- Bir Özelliği Tersine Çevir")
    print("5- Çıkış")
#Burada yönergede verilmiş olan bitlerin kutu içinde gözükmesini yaptık.
def bitgoster(bit):
    for i in f"{bit:08b}" :#08b ile sayıyı ikilik sisteme çevirdik ve 8 basamaklı olması için gerektiğinde başına sıfırlar ekledik.
        print(f"[{i}]",end="")#end="" kullanarak bitlerin alt alta değil yan yana kutucuklar içinde yazdırılmasını sağladık.
    print()#Bütün bitler yazdırıldıktan sonra alt satıra geçtik.
#Bu fonksiyonda ise kullanıcının 1 girince karşısına hangi özelliklerin açık hangilerinin kapalı olduğu gözükmektedir.
def durumgor(bit):
    ikilik=f"{bit:08b}"[::-1]#Burada bizim bitimiz sağdan başladığı için bu biti ters çevirip ikilik değişkenine atadık.
    durum=dict(zip(ozellik,ikilik))#zip ile özellikleri karşılık gelen bitlerle eşleştirdik ve dict ile bunları bir sözlüğe dönüştürdük.
    for key,value in durum.items():#items() ile sözlükteki özellikleri ve bu özelliklere karşılık gelen bit değerlerini sırayla aldık.
        if value=="1":#Burada 1 yerine "1" yazmamızın sebebi f"{bit:08b}" nin bize string döndürmesidir.
            print(f"{key}: Açık , [{value}]")#Biti 1 olan "Açık" yazdırdık.
        else:
            print(f"{key}: Kapalı , [{value}]")#Biti 0 olana ise "Kapalı" yazdırdık.Burada ya 0 ya 1 olacağı için elif yapısına gerek duymadık.
    print()
#Bu fonksiyonda ise özellik açma işlevini kodladık.
def ozellikac(bit):
    for i in ozellik:#Burada kullanıcının özellikleri görmesi için for döngüsü ile yazdırdık.
        print(i)
    while True:#Burada bir sonsuz döngü oluşturduk ve sürekli kullanıcıdan sayı almak istedik
        girdi = input("Açmak istediğiniz özelliğin başındaki sayıyı giriniz...\n")
        if girdi.isdecimal():#Burada kullanıcının girdiği ifadenin yalnızca onluk sistemdeki rakamlardan oluşup oluşmadığını kontrol ettik. Eğer oluşuyorsa bir alt satırda int tipine çevirdik.
            girdi = int(girdi)
        else:#Sayı değil ise bu yapıya girdik ve sonsuz döngüde olduğumuz için bir daha en başa "girdi" ye döndük.
            print("Lütfen geçerli bir sayı giriniz!!!")
            continue#Geçersiz girdi alındığında döngünün kalan kısmını atlayarak yeniden kullanıcıdan girdi aldık.
        if (girdi >= 0 and girdi <= 7):#Burada özelliklerimiz listede 0'dan 7'ye kadar olduğu için bunu if else yapısına soktuk.
            bit=bit|(1<<girdi)#1 sayısını girdi kadar sola kaydırarak bir maske oluşturduk. Oluşturduğumuz maskeyi elimizdeki bit değeriyle OR işlemine sokarak diğer bitleri değiştirmeden istediğimiz biti 1 yaptık.Ortada "|" kullanmamızın sebebi bit düzeyinde AND, OR, XOR gibi işlemler if else yapısı içindeki gibi "and,or" şeklinde değil "|,&,^" şeklinde kullanılır.
            return bit #Güncellenen bit değerini ana programa göndermek için return kullandık.
        else:#Sayı istediğimiz aralıkta değil ise bu yapıya girdik ve sonsuz döngüde olduğumuz için bir daha en başa "girdi" ye döndük.
            print("Geçersiz bir sayı girdiniz!!!")
#Bu fonksiyonda ise özellik kapama işlevini kodladık.
def ozellikkapa(bit):
    for i in ozellik:
        print(i)
    while True:
        girdi = input("Kapatmak istediğiniz özelliğin başındaki sayıyı giriniz...\n")
        if girdi.isdecimal():
            girdi = int(girdi)
        else:
            print("Lütfen geçerli bir sayı giriniz!!!")
            continue
        if (girdi >= 0 and girdi <= 7):
            bit = bit & ~(1 << girdi)#1 sayısını girdi kadar sola kaydırarak bir maske oluşturduk. NOT işlemiyle maskenin bitlerini tersine çevirdik. Sonrasında AND işlemi yaparak diğer bitleri değiştirmeden istediğimiz biti 0 yaptık.
            return bit
        else:
            print("Geçersiz bir sayı girdiniz!!!")
#Bu fonksiyonda ise istediğimiz biti tersine çevirdik.
def terscevir(bit):
    for i in ozellik:
        print(i)
    while True:
        girdi = input("Ters çevirmek istediğiniz özelliğin başındaki sayıyı giriniz...\n")
        if girdi.isdecimal():
            girdi = int(girdi)
        else:
            print("Lütfen geçerli bir sayı giriniz!!!")
            continue
        if (girdi >= 0 and girdi <= 7):
            bit = bit ^ (1 << girdi)#1 sayısını girdi kadar sola kaydırarak bir maske oluşturduk. XOR işlemiyle diğer bitleri değiştirmeden seçilen bit 1 ise 0, 0 ise 1 yaptık.
            return bit
        else:
            print("Geçersiz bir sayı girdiniz!!!")
#Ana işlemlerimizin olduğu kısım ise burasıdır.
while True:#Yine sonsuz döngü yapısını kullanarak kullanıcı 5 tuşuna basıp çıkış yapana kadar döngüyü devam ettirdik.
    menu()#Burada kullanıcının karşısına menüyü çıkartıp hangi işlemi yapmak istediğini sorguladık.
    sec = input("Yapmak istediğiniz işlemi giriniz: \n")
    if sec.isdecimal():#Burada alınan ifadenin rakamlardan oluşup oluşmadığını kontrol ettik eğer ki rakamlardan oluşuyosa bir alt satırda onu integer tipine çevirdik.
        sec = int(sec)
        if sec==1:#sec 1 olarak girilmişse bu "Durumları Gör" kısmına girer ve aktif hangi özelliğin açık veya kapalı olduğunu gösterir.
            durumgor(bit)
            bitgoster(bit)
        elif sec==2:#sec 2 olarak girilmişse bu "Bir Özelliği Aç" kısmına girer ve ozellikac fonksiyonu çalışır.
            bit=ozellikac(bit)#Fonksiyondan dönen güncel değeri bit değişkenine tekrar atayarak yapılan değişikliklerin korunmasını sağladık.
            bitgoster(bit)#Burada yönergede verilmiş olan bitlerin kutu içinde gözükmesini yaptık.
        elif sec==3:#sec 3 olarak girilmişse bu "Bir Özelliği Kapat" kısmına girer ve ozellikkapa fonksiyonu çalışır.
            bit=ozellikkapa(bit)
            bitgoster(bit)
        elif sec==4:#sec 4 olarak girilmişse bu "Bir Özelliği Tersine Çevir" kısmına girer ve terscevir fonksiyonu çalışır.
            bit=terscevir(bit)
            bitgoster(bit)
        elif sec==5:#sec 5 olarak girilmişse bu "Çıkış" kısmına girer ve program kapanır.
            print("Çıkış yapılmaktadır...")
            break
        else:#İstenilen bi sayı girilmediyse sonsuz döngüde olduğumuz için bir daha sayı istenir.
            print("Yanlış bir sayı tuşladınız lütfen tekrar deneyin!!!")
    else:#Sayı harici bir değer girildiyse alttaki kod çalışır ve sayı tekrardan istenir.
        print("Lütfen geçerli bir değer giriniz")


