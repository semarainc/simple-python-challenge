# ===========================================
# BAB 6: INPUT OUTPUT (IO)
# ===========================================

# --- Output dengan print() ---
print("Halo Dunia!")

# Print dengan separator dan end
print("Apel", "Jeruk", "Mangga", sep=" | ")
print("Baris ini", end=" ")
print("masih di baris yang sama")

# Print dengan format string (f-string)
nama = "Budi"
umur = 25
print(f"\nNama: {nama}, Umur: {umur} tahun")

# Format angka
harga = 1500000
print(f"Harga: Rp {harga:,}")  # dengan pemisah ribuan

pi = 3.14159265
print(f"Pi (2 desimal): {pi:.2f}")

# --- Input dari Pengguna ---
# Catatan: untuk pythontutor.com, input() mungkin perlu di-hardcode

# Cara 1: Input langsung (untuk interpreter online, ganti dengan nilai tetap)
# nama_user = input("Masukkan nama Anda: ")
# print(f"Halo, {nama_user}!")

# Cara 2: Simulasi input untuk kompatibilitas pythontutor
print("\n--- Simulasi Input ---")
nama_user = "Andi"  # Ganti dengan input("Nama: ") untuk lokal
print(f"Nama yang dimasukkan: {nama_user}")

# Input angka (perlu konversi)
# angka_str = input("Masukkan angka: ")
# angka = int(angka_str)
angka_str = "42"  # Simulasi input
angka = int(angka_str)
print(f"Angka: {angka}, Kuadratnya: {angka ** 2}")

# --- Contoh Program Interaktif (untuk dijalankan lokal) ---
print("\n--- Contoh Kalkulator Sederhana ---")

# Untuk dijalankan lokal, uncomment baris input di bawah:
# a = float(input("Masukkan angka pertama: "))
# b = float(input("Masukkan angka kedua: "))
# op = input("Masukkan operator (+, -, *, /): ")

# Simulasi untuk pythontutor:
a = 10
b = 5
op = "+"

if op == "+":
    hasil = a + b
elif op == "-":
    hasil = a - b
elif op == "*":
    hasil = a * b
elif op == "/":
    hasil = a / b if b != 0 else "Error (bagi 0)"
else:
    hasil = "Operator tidak valid"

print(f"Hasil: {a} {op} {b} = {hasil}")

# --- Tips ---
# Untuk menjalankan dengan input sungguhan di lokal:
# 1. Hapus variabel simulasi (nama_user = "Andi", dll)
# 2. Uncomment baris input()
# 3. Jalankan: python 06_input_output.py
