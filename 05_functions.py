# ===========================================
# BAB 5: FUNCTIONS
# ===========================================

# --- Fungsi Sederhana ---
def sapa():
    print("Halo, selamat datang!")

sapa()  # Memanggil fungsi

# --- Fungsi dengan Parameter ---
def sapa_nama(nama):
    print(f"Halo, {nama}!")

sapa_nama("Budi")
sapa_nama("Ani")

# --- Fungsi dengan Return ---
def tambah(a, b):
    return a + b

hasil = tambah(5, 3)
print("5 + 3 =", hasil)

# --- Fungsi dengan Default Parameter ---
def perkenalan(nama, kota="Jakarta"):
    print(f"{nama} tinggal di {kota}")

perkenalan("Andi")
perkenalan("Budi", "Surabaya")

# --- Fungsi dengan Multiple Return ---
def hitung_statistik(angka_list):
    total = sum(angka_list)
    rata_rata = total / len(angka_list)
    return total, rata_rata

data = [10, 20, 30, 40, 50]
total, rata = hitung_statistik(data)
print(f"\nData: {data}")
print(f"Total: {total}, Rata-rata: {rata}")

# --- Fungsi dengan *args (argument tidak terbatas) ---
def jumlahkan_semua(*angka):
    return sum(angka)

print("\nJumlah 1,2,3:", jumlahkan_semua(1, 2, 3))
print("Jumlah 1,2,3,4,5:", jumlahkan_semua(1, 2, 3, 4, 5))

# --- Fungsi dengan **kwargs (keyword arguments) ---
def cetak_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

print("\nInfo Mahasiswa:")
cetak_info(nama="Dewi", umur=20, jurusan="Informatika")

# --- Lambda (Fungsi Anonim) ---
kuadrat = lambda x: x ** 2
print("\nKuadrat 5:", kuadrat(5))

# Lambda untuk sorting
mahasiswa = [("Ani", 85), ("Budi", 70), ("Cici", 90)]
mahasiswa_sorted = sorted(mahasiswa, key=lambda x: x[1], reverse=True)
print("Urutan berdasarkan nilai:", mahasiswa_sorted)
