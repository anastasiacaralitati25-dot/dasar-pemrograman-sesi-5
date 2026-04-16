print("\n=== 4. Diskon Belanja ===")
belanja = int(input("Total Belanja: "))

if belanja >= 100000:
    diskon = belanja * 0.1
    print("Diskon 10%")
    print("Total Bayar =", belanja - diskon)
else:
    print("Tidak Ada Diskon")