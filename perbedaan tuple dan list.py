
# LIST 

print("\n--- LIST DATA ORGANISASI POLMAN  ---")
list_ORGANISASIPOLMAN  = []

jumlah = int(input("seberapa ORGANISASI POLMAN yang ingin dimasukan ke list"))
for i in range(jumlah):
    nama =input(f"Masukan nama ORGANISASI POLMAN ke-{i+1}: ")
    list_ORGANISASIPOLMAN.append(nama)

print("\nList ORGANISASI POLMAN saat ini:", list_ORGANISASIPOLMAN)

# Mengubah elemen list
ubah_index = int(input("Pilih index ORGANISASI POLMAN yang ingin diubah (contoh: 0): "))
nama_baru = input("Masukkan nama ORGANISASI POLMAN baru: ")
list_ORGANISASIPOLMAN [ubah_index] = nama_baru

print("List ORGANISASI POLMAN setelah diubah:", list_ORGANISASIPOLMAN)

# Bagian TUPLE (immutable)

print("\n--- TUPLE DATA ORGANISASI POLMAN ---")
jumlah_tuple = int(input("Berapa banyak ORGANISASI POLMAN yang ingin dimasukkan ke tuple? "))

temp_ORGANISASIPOLMAN = []
for i in range(jumlah_tuple):
    nama = input(f"Masukkan nama ORGANISASI POLMAN ke-{i+1}: ")
    temp_ORGANISASIPOLMAN.append(nama)

tuple_ORGANISASIPOLMAN = tuple(temp_ORGANISASIPOLMAN)
print("\nTuple ORGANISASI POLMAN:", tuple_ORGANISASIPOLMAN)

print("\nMencoba mengubah tuple... (TIDAK BISA)")
try:
    index = int(input("Pilih index ORGANISASI POLMAN yang ingin diubah pada tuple (contoh: 0): "))
    nama_baru = input("Masukkan nama baru: ")
    tuple_ORGANISASIPOLMAN[index] = nama_baru
except TypeError as e:
    print("Error:", e)

print("\nKesimpulan:")
print("List bisa diubah (mutable). Tuples tidak bisa diubah (immutable).")
