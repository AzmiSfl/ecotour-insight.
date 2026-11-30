
import csv
import os
from collections import defaultdict

INPUT = "data/fact_kualitas_udara.csv"
OUTPUT = "data/ringkasan_kualitas_udara.csv"

def angka(nilai):
    try:
        return float(nilai)
    except (ValueError, TypeError):
        return None

def analisis():
    if not os.path.exists(INPUT):
        print("Dataset integrasi tidak ditemukan.")
        return

    with open(INPUT, encoding="utf-8-sig") as file:
        data = list(csv.DictReader(file))

    kelompok = defaultdict(list)

    for row in data:
        kabupaten = row.get("kabupaten") or "Tidak diketahui"

        kelompok[kabupaten].append(row)

    hasil = []

    for kabupaten, rows in kelompok.items():
        pm25 = [
            angka(row.get("pm2_5"))
            for row in rows
        ]

        pm10 = [
            angka(row.get("pm10"))
            for row in rows
        ]

        pm25 = [x for x in pm25 if x is not None]
        pm10 = [x for x in pm10 if x is not None]

        hasil.append({
            "kabupaten": kabupaten,
            "jumlah_destinasi": len(rows),
            "rata_rata_pm2_5": (
                round(sum(pm25) / len(pm25), 2)
                if pm25 else ""
            ),
            "rata_rata_pm10": (
                round(sum(pm10) / len(pm10), 2)
                if pm10 else ""
            )
        })

    os.makedirs("data", exist_ok=True)

    with open(
        OUTPUT,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        kolom = [
            "kabupaten",
            "jumlah_destinasi",
            "rata_rata_pm2_5",
            "rata_rata_pm10"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=kolom
        )

        writer.writeheader()
        writer.writerows(hasil)

    print("Analisis berhasil!")
    print("Jumlah kabupaten:", len(hasil))
    print("Jumlah destinasi:", len(data))

if __name__ == "__main__":
    analisis()
