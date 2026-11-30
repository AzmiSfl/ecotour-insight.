
import requests
import csv
import os
from datetime import datetime

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

LOKASI = [
    {
        "nama": "Bandung",
        "latitude": -6.9175,
        "longitude": 107.6191
    },
    {
        "nama": "Bogor",
        "latitude": -6.5971,
        "longitude": 106.8060
    },
    {
        "nama": "Garut",
        "latitude": -7.2167,
        "longitude": 107.9000
    },
    {
        "nama": "Cirebon",
        "latitude": -6.7320,
        "longitude": 108.5523
    }
]

def ambil_data_udara():
    hasil = []

    for lokasi in LOKASI:
        parameter = {
            "latitude": lokasi["latitude"],
            "longitude": lokasi["longitude"],
            "current": "pm10,pm2_5,carbon_monoxide,nitrogen_dioxide",
            "timezone": "Asia/Jakarta"
        }

        response = requests.get(
            URL,
            params=parameter,
            timeout=30
        )
        response.raise_for_status()

        data = response.json()
        udara = data.get("current", {})

        hasil.append({
            "nama_lokasi": lokasi["nama"],
            "latitude": lokasi["latitude"],
            "longitude": lokasi["longitude"],
            "waktu": udara.get("time"),
            "pm2_5": udara.get("pm2_5"),
            "pm10": udara.get("pm10"),
            "co": udara.get("carbon_monoxide"),
            "no2": udara.get("nitrogen_dioxide"),
            "tanggal_pengambilan": datetime.now().strftime("%Y-%m-%d")
        })

    return hasil


def simpan_csv(data):
    os.makedirs("data", exist_ok=True)

    with open(
        "data/kualitas_udara.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        kolom = list(data[0].keys())
        writer = csv.DictWriter(file, fieldnames=kolom)

        writer.writeheader()
        writer.writerows(data)

    print("Data kualitas udara berhasil disimpan!")


if __name__ == "__main__":
    data = ambil_data_udara()
    simpan_csv(data)
    print("Jumlah lokasi:", len(data))
