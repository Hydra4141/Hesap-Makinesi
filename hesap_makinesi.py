
while True:
    islem = input("İşlem seç (+, -, *, /) veya çıkmak için 'q' yaz: ").strip()

    if islem == "q":
        print("Programdan çıkılıyor...")
        break

    sayi1 = float(input("Birinci sayıyı gir: "))
    sayi2 = float(input("İkinci sayıyı gir: "))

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
            print("Hata: Sıfıra bölme yapılamaz!")
        else:
            sonuc = sayi1 / sayi2
            print("Sonuç:", sonuc)
    else:
        print("Geçersiz işlem!")
