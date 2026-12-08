# Nama: Hikma Nuraulya S
# NIM: 22615020
# Soal 1 - Kartu Peserta Praktikum

# Soal 5: Arsip Peserta Praktikum

# DATA UJI A
peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"

print("=== DATA UJI A ===")

# Menulis tiga nama awal dengan mode w
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta_awal) + "\n")

# Menambahkan satu nama dengan mode a
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca isi file dengan mode r
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi_file = file.read()

print("Isi arsip peserta:")
print(isi_file)


# DATA UJI B
peserta_awal = ["Eko", "Fani", "Gilang"]
peserta_baru = "Hana"

print("=== DATA UJI B ===")

# Menulis ulang tiga nama awal dengan mode w
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta_awal) + "\n")

# Menambahkan satu nama dengan mode a
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca isi file dengan mode r
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi_file = file.read()

print("Isi arsip peserta:")
print(isi_file)
