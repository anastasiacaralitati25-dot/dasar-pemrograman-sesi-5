print("\n=== 8. Diskon Bertingkat ===")
totalBelanja = int(input("Masukkan Total Belanja: "))

if totalBelanja >= 500000:
    print("Diskon 20%")
elif totalBelanja >= 300000:
    print("Diskon 10%")
elif totalBelanja >= 100000:
    print("Diskon 5%")
else:
    print("Tidak Ada Diskon")