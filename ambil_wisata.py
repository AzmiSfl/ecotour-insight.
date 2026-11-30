
import requests
import csv
import os
from datetime import datetime

# Sumber data: OpenStreetMap melalui Overpass API
URL = "https://overpass-api.de/api/interpreter"

QUERY = """
[out:json][timeout:180];
area["name"="Jawa Barat"]["admin_level"="4"]
["boundary"="administrative"]->.searchArea;

(
  nwr(area.searchArea)["tourism"~"attraction|viewpoint|picnic_site|camp_site"];
  nwr(area.searchArea)["natural"~"beach|waterfall|peak|spring|cave"];
);
out center tags;
"""


def ambil_data():
    print("Mengambil data wisata alam...")

    headers = {
        "User-Agent": "EcoTourInsight/1.0 (Academic Project)",
        "Accept": "application/json"
    }

    response = requests.post(
        URL,
        data={"data": QUERY},
        headers=headers,
        timeout=200
    )

    print("Status API:", response.status_code)

    if not response.ok:
        print("Pesan server:", response.text[:1000])

    response.raise_for_status()

    hasil = response.json()
    elements = hasil.get("elements", [])

    print("Jumlah data ditemukan:", len(elements))

    return elements



def simpan_csv(elements):
    os.makedirs("data", exist_ok=True)

    nama_file = "data/wisata_alam.csv"

    with open(
        nama_file,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        kolom = [
            "wisata_id",
            "nama_wisata",
            "kategori",
            "kabupaten",
            "latitude",
            "longitude",
            "tanggal_pengambilan"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=kolom
        )

        writer.writeheader()

        jumlah = 0

        for item in elements:
            tags = item.get("tags", {})

            nama = tags.get("name")
            if not nama:
                continue

            if item["type"] == "node":
                lat = item.get("lat")
                lon = item.get("lon")
            else:
                center = item.get("center", {})
                lat = center.get("lat")
                lon = center.get("lon")

            if lat is None or lon is None:
                continue

            kategori = (
                tags.get("tourism")
                or tags.get("natural")
                or "lainnya"
            )

            kabupaten = (
                tags.get("addr:county")
                or tags.get("addr:district")
                or tags.get("addr:city")
                or "Tidak diketahui"
            )

            writer.writerow({
                "wisata_id": f'{item["type"]}_{item["id"]}',
                "nama_wisata": nama,
                "kategori": kategori,
                "kabupaten": kabupaten,
                "latitude": lat,
                "longitude": lon,
                "tanggal_pengambilan": datetime.now().strftime("%Y-%m-%d")
            })

            jumlah += 1

    print(f"Berhasil menyimpan {jumlah} data wisata.")
    print(f"File tersimpan: {nama_file}")


if __name__ == "__main__":
    data = ambil_data()
    simpan_csv(data)
