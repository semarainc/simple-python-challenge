# ===========================================
# BAB 1.2: MANIPULASI NILAI VARIABEL
# ===========================================

# Mengubah nilai variabel
saldo = 100000
print("Saldo awal:", saldo)

saldo = saldo + 50000  # Menambah saldo
print("Setelah ditambah 50000:", saldo)

saldo -= 25000  # Cara singkat mengurangi
print("Setelah dikurangi 25000:", saldo)

# Operator assignment gabungan
angka = 10
angka += 5   # sama dengan: angka = angka + 5
angka *= 2   # sama dengan: angka = angka * 2
print("Hasil operasi:", angka)

# Menukar nilai dua variabel
a = 5
b = 10
print("\nSebelum tukar: a =", a, ", b =", b)

a, b = b, a  # Cara Python menukar nilai
print("Setelah tukar: a =", a, ", b =", b)
