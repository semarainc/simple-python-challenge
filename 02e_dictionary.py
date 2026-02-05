# ===========================================
# BAB 2.5: DICTIONARY (Kamus)
# ===========================================

# Dictionary menyimpan data dalam format key:value
mahasiswa = {
    "nama": "Andi",
    "nim": "12345",
    "jurusan": "Informatika",
    "ipk": 3.75
}
print("Dictionary:", mahasiswa)

# Mengakses nilai dengan key
print("\nNama:", mahasiswa["nama"])
print("IPK:", mahasiswa["ipk"])

# Cara aman mengakses (tidak error jika key tidak ada)
print("Alamat:", mahasiswa.get("alamat", "Tidak ada"))

# Menambah dan mengubah data
mahasiswa["semester"] = 5     # Tambah key baru
mahasiswa["ipk"] = 3.80       # Ubah nilai yang ada
print("Setelah diubah:", mahasiswa)

# Menghapus data
del mahasiswa["nim"]
print("Setelah hapus nim:", mahasiswa)

# Mengakses semua keys dan values
print("\nSemua keys:", list(mahasiswa.keys()))
print("Semua values:", list(mahasiswa.values()))

# Iterasi dictionary
print("\nIterasi:")
for key, value in mahasiswa.items():
    print(f"  {key}: {value}")

# Cek keberadaan key
print("\n'nama' ada?:", "nama" in mahasiswa)
print("'nim' ada?:", "nim" in mahasiswa)
