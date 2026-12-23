
sayi1 = float(input("Birinci sayıyı girin: "))
sayi2 = float(input("İkinci sayıyı girin: "))
islem = input("İşlem operatörünü girin (+, -, *, /): ")

if islem == "+":
    sonuc = sayi1 + sayi2
    print("Sonuç:", sonuc)
elif islem == "-":
    sonuc = sayi1 - sayi2
    print("Sonuç:", sonuc)
elif islem == "*":
    sonuc = sayi1 * sayi2
    print("Sonuç:", sonuc)
elif islem == "/":
    if sayi2 == 0:
        print("Hata: Bir sayı sıfıra bölünemez!")
    else:
        sonuc = sayi1 / sayi2
        print("Sonuç:", sonuc)
else:
    print("Geçersiz operatör!")
