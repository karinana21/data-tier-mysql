import random
from faker import Faker

fake = Faker('id_ID')

TOTAL = 20
file_name = "transaksi_data_20.sql"

with open(file_name, "w", encoding="utf-8") as f:
    f.write(
        "INSERT INTO transaksi "
        "(kode_barang,jenis,jumlah,stok_sebelum,stok_sesudah,created_at) VALUES\n"
    )

    stok_map = {}

    for i in range(1, TOTAL + 1):
        kode = f"BRG{random.randint(1,20):06d}"  # SESUAI barang 20 data
        stok_awal = stok_map.get(kode, random.randint(20,200))

        jenis = random.choice(["MASUK", "KELUAR"])
        jumlah = random.randint(1,20)

        if jenis == "KELUAR" and stok_awal < jumlah:
            jenis = "MASUK"

        stok_akhir = stok_awal + jumlah if jenis == "MASUK" else stok_awal - jumlah
        stok_map[kode] = stok_akhir

        waktu = fake.date_time_between("-30d", "now") \
                     .strftime("%Y-%m-%d %H:%M:%S")

        row = f"('{kode}','{jenis}',{jumlah},{stok_awal},{stok_akhir},'{waktu}')"

        if i == TOTAL:
            row += ";\n"   # ⬅️ BARIS TERAKHIR
        else:
            row += ",\n"

        f.write(row)

print("transaksi_data_20.sql selesai")
