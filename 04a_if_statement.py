# ===========================================
# BAB 4.1: IF STATEMENT
# ===========================================

nilai = 78

# If sederhana
if nilai >= 60:
    print("Selamat, Anda lulus!")

# If-else
print("\n--- If-Else ---")
if nilai >= 75:
    print("Grade: B")
else:
    print("Grade: C")

# If-elif-else (kondisi bertingkat)
print("\n--- If-Elif-Else ---")
print("Nilai:", nilai)
if nilai >= 90:
    print("A - Sangat Baik")
elif nilai >= 80:
    print("B - Baik")
elif nilai >= 70:
    print("C - Cukup")
elif nilai >= 60:
    print("D - Kurang")
else:
    print("E - Tidak Lulus")

# If bersarang (nested if)
print("\n--- Nested If ---")
umur = 25
punya_sim = True

if umur >= 17:
    if punya_sim:
        print("Boleh menyetir")
    else:
        print("Harus punya SIM dulu")
else:
    print("Belum cukup umur")

# Kondisi gabungan dengan and/or
print("\n--- Kondisi Gabungan ---")
skor = 85
kehadiran = 90

if skor >= 80 and kehadiran >= 80:
    print("Mendapat sertifikat")
else:
    print("Tidak memenuhi syarat")
