# ===========================================
# BAB 2.4: BOOLEAN (Benar/Salah)
# ===========================================

# Boolean hanya punya dua nilai: True atau False
sudah_makan = True
hujan = False

print("Sudah makan:", sudah_makan)
print("Hujan:", hujan)
print("Tipe:", type(sudah_makan))

# Hasil perbandingan adalah boolean
print("\n--- Hasil Perbandingan ---")
print("10 > 5:", 10 > 5)
print("3 == 4:", 3 == 4)
print("5 != 3:", 5 != 3)
print("10 >= 10:", 10 >= 10)

# Operator logika
print("\n--- Operator Logika ---")
a = True
b = False
print("a and b:", a and b)  # DAN: keduanya harus True
print("a or b:", a or b)    # ATAU: salah satu True cukup
print("not a:", not a)      # NEGASI: kebalikan

# Boolean dalam kondisi
nilai = 75
lulus = nilai >= 60
print("\nNilai:", nilai)
print("Lulus:", lulus)

# Nilai yang dianggap False
print("\n--- Nilai yang False ---")
print("bool(0):", bool(0))
print("bool(''):", bool(''))      # String kosong
print("bool([]):", bool([]))      # List kosong
print("bool(None):", bool(None))
