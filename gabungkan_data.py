
import csv
import requests
import os
import time
from datetime import datetime

AIR_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

INPUT_FILE = "data/wisata_alam.csv"
OUTPUT_FILE = "data/fact_kualitas_udara.csv"

def proses_data():

    if not os.path.exists(INPUT_FILE):
        print("File wisata_alam.csv belum tersedia.")
        return

    with open(INPUT_FILE, encoding="utf-8-sig") as file:
        wisata = list(csv.DictReader(file))

    hasil = []

    # Batasi dahulu 20 destinasi untuk menghindari
    # terlalu banyak permintaan API.
    for tempat in wisata[:20]:

        try:
            params = {
                "latitude": tempat["latitude"],
                "longitude": tempat["longitude"],
                "current": "pm10,pm2_5",
                "timezone": "Asia/Jakarta"
            }

            response = requests.get(
                AIR_URL,
                params=params,
                timeout=30
            )

            response.raise_for_status()
            data = response.json()
            udara = data.get("current", {})

            hasil.append({
                "wisata_id": tempat["wisata_id"],
                "nama_wisata": tempat["nama_wisata"],
                "kategori": tempat["kategori"],
                "kabupaten": tempat["kabupaten"],
                "latitude": tempat["latitude"],
                "longitude": tempat["longitude"],
                "waktu": udara.get("time"),
                "pm2_5": udara.get("pm2_5"),
                "pm10": udara.get("pm10"),
                "tanggal_pengambilan": datetime.now().strftime("%Y-%m-%d")
            })

            print("Berhasil:", tempat["nama_wisata"])

            time.sleep(1)

        except Exception as error:
            print("Gagal:", tempat["nama_wisata"], error)

    os.makedirs("data", exist_ok=True)

    if hasil:
        with open(
            OUTPUT_FILE,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=hasil[0].keys()
            )

            writer.writeheader()
            writer.writerows(hasil)

        print("Data Warehouse berhasil dibuat!")
        print("Jumlah data:", len(hasil))
    else:
        print("Belum ada data yang berhasil diambil.")


if __name__ == "__main__":
    proses_data()
