# ===========================================
# BAB 2.3: LIST (Daftar)
# ===========================================

# List adalah kumpulan data yang terurut dan bisa diubah
buah = ["apel", "jeruk", "mangga", "pisang"]
angka = [1, 2, 3, 4, 5]
campuran = ["teks", 10, 3.14, True]  # Bisa campur tipe

print("List buah:", buah)
print("List angka:", angka)

# Mengakses elemen (index mulai dari 0)
print("\nBuah pertama:", buah[0])
print("Buah terakhir:", buah[-1])

# Mengubah elemen
buah[1] = "anggur"
print("Setelah diubah:", buah)

# Menambah elemen
buah.append("semangka")       # Tambah di akhir
print("Setelah append:", buah)

buah.insert(0, "melon")       # Sisipkan di index 0
print("Setelah insert:", buah)

# Menghapus elemen
buah.remove("apel")           # Hapus berdasarkan nilai
print("Setelah remove:", buah)

terakhir = buah.pop()         # Hapus dan ambil elemen terakhir
print("Yang dihapus:", terakhir)
print("List sekarang:", buah)

# Slicing list
print("\nSlicing [1:3]:", buah[1:3])

# Panjang list
print("Jumlah elemen:", len(buah))
