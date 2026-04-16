print("=== 1. Cek Kelulusan ===")
nilai = int(input("Masukkan Nilai: "))
absensi = int(input("Masukkan Absensi: "))

if nilai > 70 and absensi > 50:
    print("Lulus")
elif (nilai < 70 and absensi > 70) or (nilai > 70 and absensi < 50):
    print("Boleh Perbaikan")
else:
    print("Tidak Lulus dan Tidak Bisa Perbaikan")
