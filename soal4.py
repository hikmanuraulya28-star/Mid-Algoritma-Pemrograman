# Nama: Hikma Nuraulya S
# NIM: 22615020
# Soal 1 - Kartu Peserta Praktikum

# Soal 4: Antrean Konsultasi Mahasiswa

# Data Uji A
antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

print("=== DATA UJI A ===")

# Menambahkan mahasiswa baru di belakang
antrean.append(nama_baru)

# Menyisipkan mahasiswa prioritas di depan
antrean.insert(0, nama_prioritas)

# Melayani dan mengeluarkan orang pertama
dilayani = antrean.pop(0)

# Menampilkan hasil
print("Nama yang dilayani :", dilayani)
print("Sisa antrean       :", antrean)
print("Jumlah orang       :", len(antrean))
print("Dua nama terdepan  :", antrean[:2])


# Data Uji B
antrean = ["Fani", "Gilang", "Hana"]
nama_baru = "Indra"
nama_prioritas = "Joko"

print("\n=== DATA UJI B ===")

# Menambahkan mahasiswa baru di belakang
antrean.append(nama_baru)

# Menyisipkan mahasiswa prioritas di depan
antrean.insert(0, nama_prioritas)

# Melayani dan mengeluarkan orang pertama
dilayani = antrean.pop(0)

# Menampilkan hasil
print("Nama yang dilayani :", dilayani)
print("Sisa antrean       :", antrean)
print("Jumlah orang       :", len(antrean))
print("Dua nama terdepan  :", antrean[:2])
