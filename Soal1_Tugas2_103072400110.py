import numpy as np

data =[]
# input jumlah mahasiswa
n = int(input("Masukkan jumlah mahasiswa: "))

for i in range(n):
    print(f"\nData Mahasiswa ke-{i+1}")
    nama = input("Nama: ")
    nim = input("NIM: ")
    nilai = float(input("Nilai: "))
    tahun = int(input("Tahun Masuk: "))
    
    data.append ([nama, nim, nilai, tahun])

# menampilkan semua data
print("\n===== Data Mahasiswa =====")
for mhs in data:
    print("Nama:", mhs[0],
          "| NIM:", mhs[1],
          "| Nilai:", mhs[2],
          "| Tahun Masuk:", mhs[3])
# menghitung statistik nilai
nilai_array = np.array([mhs[2] for mhs in data])
print("\n===== Statistik Nilai =====")
print("Nilai Tertinggi :", np.max(nilai_array))
print("Nilai Terendah  :", np.min(nilai_array))
print("Nilai Rata-rata :", np.mean(nilai_array))

# pencarian mahasiswa
cari = input("\nMasukkan Nama atau NIM yang ingin dicari: ")

for mhs in data:
    if mhs[0] == cari or mhs[1] == cari:
        print("\nData Mahasiswa Ditemukan:")
        print("Nama:", mhs[0])
        print("NIM:", mhs[1])
        print("Nilai:", mhs[2])
        print("Tahun Masuk:", mhs[3])
        break
else:
    print("Mahasiswa tidak ditemukan.")