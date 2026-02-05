# ===========================================
# BAB 4.2: LOOPING (Perulangan)
# ===========================================

# --- For Loop dengan Range ---
print("--- For Loop dengan Range ---")
for i in range(5):  # 0, 1, 2, 3, 4
    print("Iterasi ke-", i)

# Range dengan start dan step
print("\nRange(2, 10, 2):", end=" ")
for i in range(2, 10, 2):  # 2, 4, 6, 8
    print(i, end=" ")
print()

# --- For Loop dengan List ---
print("\n--- For Loop dengan List ---")
buah = ["apel", "jeruk", "mangga"]
for item in buah:
    print("Buah:", item)

# --- For dengan Enumerate (dapat index) ---
print("\n--- For dengan Enumerate ---")
for idx, item in enumerate(buah):
    print(f"{idx + 1}. {item}")

# --- While Loop ---
print("\n--- While Loop ---")
counter = 1
while counter <= 5:
    print("Counter:", counter)
    counter += 1

# --- Break: Menghentikan Loop ---
print("\n--- Break ---")
for i in range(10):
    if i == 5:
        print("Berhenti di", i)
        break
    print("Angka:", i)

# --- Continue: Lewati Iterasi ---
print("\n--- Continue ---")
for i in range(5):
    if i == 2:
        continue  # Lewati angka 2
    print("Angka:", i)

# --- Nested Loop (Loop Bersarang) ---
print("\n--- Nested Loop ---")
for baris in range(1, 4):
    for kolom in range(1, 4):
        print(f"({baris},{kolom})", end=" ")
    print()  # Pindah baris
