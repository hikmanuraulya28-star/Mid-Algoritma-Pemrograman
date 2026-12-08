# Nama: Hikma Nuraulya S
# NIM: 22615020
# Soal 2 - Nota Pembelian Paket Praktikum

produk = ("Paket Kabel", 25000)
jumlah = int(input("Masukkan jumlah paket: "))

nama_paket = produk[0]
harga = produk[1]
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = subtotal * 0.10
else:
    diskon = 0

bayar = subtotal - diskon

print("\n============= NOTA PEMBELIAN =============")
print(f"{'Nama Paket':<18}: {nama_paket:<20}")
print(f"{'Jumlah':<18}: {jumlah:>10}")
print(f"{'Harga':<18}: Rp{harga:>15,.2f}")
print(f"{'Subtotal':<18}: Rp{subtotal:>15,.2f}")
print(f"{'Diskon':<18}: Rp{diskon:>15,.2f}")
print(f"{'Total Bayar':<18}: Rp{bayar:>15,.2f}")
