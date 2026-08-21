#Conditions (if / elif / else)

produk = [
    {"nama": "Laptop", "stok": 25},
    {"nama": "Smartphone", "stok": 50},
    {"nama": "Tablet", "stok": 30} 
]

for item in produk:
    if item["stok"] < 30:
        print(item["nama"], "stok menipis!!")
    else:
        print(item["nama"], "stok aman")