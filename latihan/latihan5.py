# Object-Oriented Programming (OOP) in Python

class Produk:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def total_nilai_stok(self):
        return self.harga * self.stok

laptop = Produk("Laptop", 15000000, 25)
tablet = Produk("Tablet", 3000000, 30)
smartphone = Produk("Smartphone", 5000000, 50)

daftar_produk = [laptop, tablet, smartphone]
for produk in daftar_produk:
    total = produk.total_nilai_stok()
    print(produk.nama, "- Total nilai stok: Rp", total)