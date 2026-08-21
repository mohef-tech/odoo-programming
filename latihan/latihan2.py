# Functions

harga = 15000000
stok = 25

def hitung_total_harga(harga, stok):
    total_harga = harga * stok
    return total_harga

total_harga = hitung_total_harga(harga, stok)
print("Total Harga= Rp", total_harga)