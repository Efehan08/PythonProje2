print("Sanal Kamera ve El Takip Sistemi")
isim = input("İsminizi Girin: ")
kayitli_hareketler = ["Yumruk", "Açık El", "İki Parmak"]
ekran_genislik = 1920
ekran_yukseklik = 1080
for i in range(1,6,1):
    print(f"---Kare: {i} İşleniyor---\n")
    secim = input("1- Kayıtlı Hareketleri Listele\n2- Sisteme Yeni Harket Öğret\n3- Hatalı Hareketi Sistemden Sil\n4- Koordinat Simülasyonu Yap\n5- Kamerayı Kapat")
    match secim:
        case 1:
            for i in range(len(kayitli_hareketler)):
                print("- ",kayitli_hareketler[i])
        case 2:
            eklenecek = input("Eklemek İstediğiniz Hareketin İsmini Girin: ")
            kayitli_hareketler.append(eklenecek)
        case 3:
            silinecek = input("Silmek İstediğiniz Hareketin Adını Girin: ")
            if silinecek in kayitli_hareketler:
                kayitli_hareketler.remove(silinecek)
            else:
                print("Bu Harekt Sistemde Bulunamadı!")
        case 4:
            x_koordinati = int(input("Elinizin x Koordinatında ki Yerini Girin: "))
            y_koordinati = int(input("Elinizin y Koordinatında ki Yerini Girin: "))
            if x_koordinati > 1920 or y_koordinati > 1080:
                print("HATA: Koordinatlar Ekranın Dışında")
            elif x > 960 and y > 540:
                print("El Sağ Alt Köşede.")
            else:
                print("El Ekranın İçinde Takip Ediliyor.")
        case 5:
            print("Kamera Kapatılıyor...")
            break
        case _:
            print("Geçersiz Kommut Girdiniz!\n")
            continue
