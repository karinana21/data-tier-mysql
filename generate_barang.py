import random
from faker import Faker

fake = Faker('id_ID')

TOTAL = 20
file_name = "barang_data_20.sql"

kategori = [
    'Elektronik','ATK','Furniture','Peralatan Kantor',
    'Komputer','Jaringan','Aksesoris','Laboratorium',
    'Gudang','Kebersihan'
]

with open(file_name, "w", encoding="utf-8") as f:
    f.write("INSERT INTO barang (kode_barang,nama_barang,kategori,stok,harga) VALUES\n")

    for i in range(1, TOTAL + 1):
        kode = f"BRG{i:06d}"
        nama = fake.word().capitalize() + " " + fake.word().capitalize()
        kat = random.choice(kategori)
        stok = random.randint(10, 300)
        harga = random.randint(5000, 500000)

        row = f"('{kode}','{nama}','{kat}',{stok},{harga})"

        if i == TOTAL:
            row += ";\n"   # BARIS TERAKHIR
        else:
            row += ",\n"

        f.write(row)

print("barang_data_20.sql selesai")
