class Produk:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def total_nilai_stok(self):
        return self.harga * self.stok


# class ProdukElektronik(Produk):          # ← mewarisi dari Produk
#     def __init__(self, nama, harga, stok, garansi_bulan):
#         super().__init__(nama, harga, stok)   # panggil constructor induk
#         self.garansi_bulan = garansi_bulan

#     def info_garansi(self):
#         return f"{self.nama} bergaransi {self.garansi_bulan} bulan"

# laptop = ProdukElektronik("Laptop", 15000000, 25, 12)
# print("total nilai stok:", laptop.total_nilai_stok())
# print("info garansi:", laptop.info_garansi())


class ProdukJasa(Produk):
    def __init__(self, nama, harga, stok, durasi_hari):
        super().__init__(nama, harga, stok)
        self.durasi_hari = durasi_hari

    def info_durasi(self):
        return f"{self.nama} memiliki durasi {self.durasi_hari} hari"

jasa_konsultasi = ProdukJasa("Konsultasi", 500000, 10, 30)
print("masa:", jasa_konsultasi.info_durasi())