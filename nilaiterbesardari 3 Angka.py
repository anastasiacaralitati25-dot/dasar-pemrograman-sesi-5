print("\n=== 3. Nilai Terbesar ===")
a = int(input("Masukkan Angka 1: "))
b = int(input("Masukkan Angka 2: "))
c = int(input("Masukkan Angka 3: "))

terbesar = a

if b > terbesar:
    terbesar = b
if c > terbesar:
    terbesar = c

print("Angka Terbesar =", terbesar)
