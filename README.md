# Pemerataan Sinyal 4G di Indonesia (GEMASTIK XVIII, Penambangan Data)

Untuk babak kedua GEMASTIK XVIII, tim kami membandingkan cakupan 4G antarwilayah. Saya menghitung berapa kilometer persegi di tiap desa yang belum mendapat sinyal. Ukuran ini memperlihatkan mengapa sebuah desa besar bisa punya celah layanan yang luas meski sebagian wilayahnya sudah terjangkau.

## Hasil utama

Data: 81.826 desa di 515 kabupaten/kota dan 34 provinsi, dengan persentase wilayah desa yang terjangkau sinyal 4G.

- Rata-rata desa sudah terjangkau 4G di 90,7% wilayahnya, tetapi hanya 81,9% untuk sinyal berkualitas baik.
- 17,4% desa memiliki cakupan 4G di bawah 90%, dan 8,6% desa di bawah 50%.
- Karena desa dengan cakupan rendah umumnya sangat luas, sekitar 800 ribu km² dari 1,79 juta km² total wilayah desa (45%) belum terjangkau 4G. Desa kecil dan desa luas mendapat bobot yang sama dalam rata-rata per desa. Dalam hitungan luas, setiap kilometer persegi mendapat bobot yang sama.
- Skor prioritas pembangunan = (1 − cakupan 4G) × luas desa, yaitu luas wilayah desa yang belum terjangkau. Sepuluh desa teratas ada di Papua, Papua Barat, dan Kalimantan.

![10 desa dengan wilayah tanpa 4G terluas](docs/desa_prioritas.png)

## Keterbatasan

- **Model klasifikasi.** Label "sinyal kurang" dibuat dari cakupan 4G semua kualitas (< 90%). Fitur modelnya memuat cakupan 4G sinyal baik, yang berkorelasi 0,87 dengan sumber label. Akurasi sekitar 95% (Random Forest, Gradient Boosting, Regresi Logistik) karena itu lebih banyak mencerminkan kedekatan fitur dengan label daripada kemampuan memprediksi desa yang belum punya data sinyal. Model yang lebih bermakna butuh fitur di luar data sinyal, misalnya kepadatan penduduk, topografi, atau jarak ke menara, yang tidak tersedia di dataset ini.
- **Baris total.** Baris terakhir file data berisi total nasional, dan notebook belum membuangnya. Akibatnya grafik prioritas di notebook hanya menampilkan 9 desa. Angka dan grafik di README ini dihitung ulang tanpa baris tersebut.
- **Skor prioritas** hanya memakai luas wilayah, jadi desa luas dengan sedikit penduduk ikut terangkat. Bobot jumlah penduduk atau luas permukiman akan membuat urutannya lebih tepat untuk perencanaan.

## Isi

| Folder | Isi |
|---|---|
| `notebooks/01_eksplorasi_cakupan_4g.ipynb` | Eksplorasi data cakupan 4G per desa |
| `notebooks/02_analisis_gradient_boosting_4g.ipynb` | Model Gradient Boosting dan visualisasi desa prioritas |
| `data/` | Tabel banyaknya desa penerima sinyal internet telepon seluler 4G (`.xlsx`) |
| `output/ringkasan_nasional.csv` | Ringkasan nasional: jumlah desa, kabupaten/kota, dan provinsi |
| `laporan/` | Laporan lomba (`.docx`) |

## Menjalankan

```bash
pip install -r requirements.txt
jupyter notebook notebooks/
```
Notebook membaca data lewat `../data/`, jadi jalankan dari folder `notebooks/`.
