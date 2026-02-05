# ===========================================
# BAB 3: OPERATOR
# ===========================================

# --- Operator Aritmatika ---
a = 15
b = 4

print("a =", a, ", b =", b)
print("Penjumlahan (a + b):", a + b)
print("Pengurangan (a - b):", a - b)
print("Perkalian (a * b):", a * b)
print("Pembagian (a / b):", a / b)
print("Pembagian bulat (a // b):", a // b)
print("Sisa bagi/modulo (a % b):", a % b)
print("Pangkat (a ** 2):", a ** 2)

# --- Operator Perbandingan ---
x = 10
y = 20
print("\nx =", x, ", y =", y)
print("x == y:", x == y)  # Sama dengan
print("x != y:", x != y)  # Tidak sama
print("x > y:", x > y)    # Lebih besar
print("x < y:", x < y)    # Lebih kecil
print("x >= 10:", x >= 10) # Lebih besar sama dengan
print("x <= 10:", x <= 10) # Lebih kecil sama dengan

# --- Operator Logika ---
p = True
q = False
print("\np =", p, ", q =", q)
print("p and q:", p and q)  # DAN: keduanya harus True
print("p or q:", p or q)    # ATAU: salah satu True
print("not p:", not p)      # NEGASI: kebalikan

# --- Contoh Kombinasi ---
nilai = 75
lulus = nilai >= 60 and nilai <= 100
print("\nNilai:", nilai)
print("Lulus (60-100):", lulus)

# --- Operator Keanggotaan ---
daftar = [1, 2, 3, 4, 5]
print("\nDaftar:", daftar)
print("3 in daftar:", 3 in daftar)
print("10 in daftar:", 10 in daftar)
print("10 not in daftar:", 10 not in daftar)
