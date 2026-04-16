print("\n=== 9. Login 3 Percobaan ===")
password_benar = "admin123"
berhasil = False

for i in range(3):
    coba = input("Masukkan Password: ")
    if coba == password_benar:
        berhasil = True
        break
    else:
        print("Password Salah")

if berhasil:
    print("Login Berhasil")
else:
    print("Akun Terkunci")