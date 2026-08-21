# Lists & Loops

produk = [
    {"nama": "Laptop", "harga": 15000000, "stok": 25},
    {"nama": "Smartphone", "harga": 5000000, "stok": 50},
    {"nama": "Tablet", "harga": 3000000, "stok": 30} 
]

total_produk = 0
for item in produk:
    total = item["harga"] * item["stok"]
    print(item["nama"], "- Total nilai stok: Rp", total)