print("\n=== 6. Panggilan Usia ===")
usia = int(input("Masukkan Umur: "))

if 1 <= usia <= 5:
    print("Balita")
elif 6 <= usia <= 12:
    print("Anak-anak")
elif 13 <= usia <= 17:
    print("Remaja")
else:
    print("Dewasa")
