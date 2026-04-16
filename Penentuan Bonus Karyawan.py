print("\n=== 10. Bonus Karyawan ===")
masa_kerja = int(input("Masukkan Masa Kerja (tahun): "))
performa = input("Masukkan Performa (baik/tidak): ")

if masa_kerja >= 5 and performa.lower() == "baik":
    print("Bonus Besar")
elif masa_kerja >= 5 or performa.lower() == "baik":
    print("Bonus Kecil")
else:
    print("Tidak Mendapat Bonus")