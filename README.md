EcoTour Insight

1. Deskripsi Proyek

EcoTour Insight merupakan proyek Data Warehouse sederhana yang mengintegrasikan data destinasi wisata alam dan kualitas udara untuk mendukung analisis potensi wisata berbasis lingkungan.

2. Sumber Data

- OpenStreetMap (Overpass API): Mengambil informasi destinasi wisata alam.
- Open-Meteo Air Quality API: Mengambil informasi kualitas udara seperti PM2.5 dan PM10.

3. Proses Pengolahan Data

1. Mengambil data destinasi wisata alam.
2. Mengambil data kualitas udara.
3. Menggabungkan data wisata dan kualitas udara berdasarkan koordinat.
4. Melakukan analisis rata-rata kualitas udara berdasarkan kabupaten.
5. Menyimpan hasil pengolahan dalam format CSV.

4. Struktur Data Warehouse

- "wisata_alam.csv"
- "kualitas_udara.csv"
- "fact_kualitas_udara.csv"
- "ringkasan_kualitas_udara.csv"

5. Teknologi yang Digunakan

- Python
- Requests
- GitHub
- GitHub Actions
- GitHub Pages
- HTML, CSS, JavaScript
- Chart.js

6. Otomatisasi

Pengambilan dan pengolahan data dijalankan secara otomatis menggunakan GitHub Actions sesuai jadwal workflow.

7. Dashboard

Dashboard digunakan untuk menampilkan ringkasan data wisata alam dan kualitas udara dalam bentuk grafik dan tabel.

8. Tujuan

Memberikan gambaran hubungan informasi destinasi wisata alam dengan kondisi kualitas udara sebagai bahan analisis dan pendukung pengambilan keputusan.