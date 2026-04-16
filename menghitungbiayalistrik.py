print("\n=== 2. Biaya Listrik ===")
kwh = int(input("Masukkan Pemakaian KWH: "))
total = 0

if kwh <= 100:
    total = kwh * 500
elif kwh <= 300:
    total = (100 * 500) + ((kwh - 100) * 1000)
elif kwh <= 1000:
    total = (100 * 500) + (200 * 1000) + ((kwh - 300) * 2000)

print("Total Biaya: Rp", total)
