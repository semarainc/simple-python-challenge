# ===========================================
# BAB 2.1: INTEGER (Bilangan Bulat)
# ===========================================

# Integer adalah bilangan bulat tanpa desimal
angka = 42
negatif = -10
nol = 0

print("Positif:", angka, "- Tipe:", type(angka))
print("Negatif:", negatif)
print("Nol:", nol)

# Operasi matematika dengan integer
a = 15
b = 4
print("\na =", a, ", b =", b)
print("Penjumlahan:", a + b)
print("Pengurangan:", a - b)
print("Perkalian:", a * b)
print("Pembagian:", a / b)        # Hasilnya float
print("Pembagian bulat:", a // b) # Hasilnya integer
print("Modulo (sisa bagi):", a % b)
print("Pangkat:", a ** 2)

# Konversi ke integer
dari_float = int(3.7)    # Hasilnya 3 (dibulatkan ke bawah)
dari_string = int("100")
print("\nKonversi:", dari_float, dari_string)
