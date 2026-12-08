# Nama: Hikma Nuraulya S
# NIM: 22615020
# Soal 3 - Rekap Nilai Praktikum

data = [
    ("Dinda", 100, 90),
    ("Eko", 60, 70),
    ("Fani", 85, 75)
]

total_nilai_akhir = 0

print(f"{'Nama':<12}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
print("-" * 47)

for nama, tugas, kuis in data:
    nilai_akhir = (0.60 * tugas) + (0.40 * kuis)
    total_nilai_akhir += nilai_akhir
    print(f"{nama:<12}{tugas:>10.2f}{kuis:>10.2f}{nilai_akhir:>15.2f}")

rata_rata = total_nilai_akhir / len(data)
print("-" * 47)
print(f"{'Rata-rata kelas':<32}{rata_rata:>15.2f}")
