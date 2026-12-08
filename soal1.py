# Nama: Hikma Nuraulya S
# NIM: 22615020
# Soal 1 - Kartu Peserta Praktikum

nama = input("Masukkan nama: ").strip().title()
nim = input("Masukkan NIM: ").strip()
kelas = input("Masukkan kelas: ").strip().upper()

kode_peserta = kelas + "-" + nim[-3:]

print("\n===== KARTU PESERTA PRAKTIKUM =====")
print(f"{'Nama':<15}: {nama}")
print(f"{'NIM':<15}: {nim}")
print(f"{'Kelas':<15}: {kelas}")
print(f"{'Kode Peserta':<15}: {kode_peserta}")
