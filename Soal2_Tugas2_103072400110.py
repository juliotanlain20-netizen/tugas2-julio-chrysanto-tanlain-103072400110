import numpy as np

data = []

n = int(input("Masukkan jumlah barang: "))

for i in range(n):
    print(f"\nData Barang ke-{i+1}")
    nama = input("Nama Barang: ")
    kode = input("Kode Barang: ")
    jumlah = int(input("Jumlah: "))
    harga = float(input("Harga per Unit: "))
    
    data.append([nama, kode, jumlah, harga])

print("\n===== Data Inventaris =====")
for barang in data:
    total = barang[2] * barang[3]
    print("Nama:", barang[0],
          "| Kode:", barang[1],
          "| Jumlah:", barang[2],
          "| Harga:", barang[3],
          "| Total:", total)

# menghitung total nilai inventaris menggunakan numpy
jumlah_array = np.array([barang[2] for barang in data])
harga_array = np.array([barang[3] for barang in data])

total_inventaris = np.sum(jumlah_array * harga_array)

print("\nTotal nilai inventaris gudang:", total_inventaris)

# pencarian barang
cari = input("\nMasukkan Nama atau Kode Barang yang dicari: ")

for barang in data:
    if barang[0] == cari or barang[1] == cari:
        print("\nBarang ditemukan:")
        print("Nama Barang :", barang[0])
        print("Kode Barang :", barang[1])
        print("Jumlah      :", barang[2])
        print("Harga/Unit  :", barang[3])
        print("Total Nilai :", barang[2] * barang[3])
        break
else:
    print("Barang tidak ditemukan.")