# ===========================================
# BAB 2.2: STRING (Teks)
# ===========================================

# String adalah teks, bisa pakai " atau '
kalimat = "Halo, Python!"
nama = 'Ani'
print("String:", kalimat)

# Menggabungkan string (concatenation)
sapaan = "Selamat pagi, " + nama + "!"
print(sapaan)

# Mengakses karakter (index mulai dari 0)
teks = "Python"
print("\nTeks:", teks)
print("Huruf pertama:", teks[0])
print("Huruf terakhir:", teks[-1])
print("Panjang string:", len(teks))

# Slicing (memotong string)
print("Karakter 0-2:", teks[0:3])  # Pyt
print("Dari index 2:", teks[2:])   # thon

# Method string yang berguna
pesan = "  halo dunia  "
print("\nOriginal:", repr(pesan))
print("Upper:", pesan.upper())
print("Lower:", pesan.lower())
print("Strip:", pesan.strip())      # Hapus spasi
print("Replace:", pesan.replace("dunia", "python"))

# Format string (f-string)
nama = "Budi"
umur = 25
print(f"\n{nama} berumur {umur} tahun")
