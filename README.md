# Pemerataan Sinyal 4G di Indonesia (GEMASTIK XVIII, Penambangan Data)

## Wilayah mana yang naik prioritas 4G?

Sumatera Selatan berada di urutan ke-11 untuk luas seluruh wilayah tanpa 4G, tetapi naik ke urutan kedua untuk luas permukiman tanpa 4G. Sasaran pembangunan menentukan urutan prioritas.

![Kesenjangan terbesar per provinsi](insights/figure.svg)

[Studi interaktif](https://kiel0712.github.io/sinyal-4g.html?lang=id) · [Tabel hasil](insights/results.csv) · [Kode Python](insights/report.py)

Saya mengalikan masing-masing luas dengan proporsi yang belum terlayani. Setelah mengeluarkan total nasional dan mempertahankan baris data pertama, tersisa 81.827 baris dengan 81.768 kode awal berbeda di 515 kabupaten dan kota.

Beberapa kode berulang. Luas permukiman hanya pendekatan untuk lokasi penduduk. Jumlah penduduk, topografi, dan biaya jaringan tetap perlu ditinjau sebelum memilih lokasi.

Jalankan `python insights/report.py` dari akar repositori untuk menghitung ulang tabel hasil. Gunakan pandas dan openpyxl.

Untuk babak kedua GEMASTIK XVIII, tim kami membandingkan cakupan 4G antarwilayah. Saya menghitung berapa kilometer persegi di tiap desa yang belum mendapat sinyal. Ukuran ini memperlihatkan mengapa sebuah desa besar bisa punya celah layanan yang luas meski sebagian wilayahnya sudah terjangkau.

<!-- detail -->
### Provinsi mana yang paling naik di lima besar?

Nusa Tenggara Timur berada di urutan ke-18 berdasarkan luas wilayah tanpa 4G dan ketiga berdasarkan luas permukiman tanpa 4G. Sumatera Selatan naik sembilan peringkat. Keduanya masuk lima besar saat fokusnya beralih ke permukiman.

![Celah 4G · peringkat provinsi](insights/detail.svg)

Saya mengurutkan 34 provinsi menurut luas area tanpa sinyal pada batas wilayah di data sumber. Grafik memuat lima kesenjangan permukiman terbesar. Peringkat luas tidak menunjukkan jumlah penduduk terdampak.

[Data grafik](insights/detail.csv) · [Skrip Python](insights/detail.py) · [Buka visualisasi](https://kiel0712.github.io/sinyal-4g.html?lang=id#detail-study)

Jalankan `python insights/detail.py` dari akar repositori untuk menghasilkan kembali tabel ini dari data yang disertakan.

<!-- /detail -->

## Hasil utama

Data: 81.827 baris dengan ID lengkap unik (81.768 awalan kode) di 515 kabupaten/kota dan 34 provinsi, dengan persentase wilayah desa yang terjangkau sinyal 4G.

- Rata-rata desa sudah terjangkau 4G di 90,7% wilayahnya, tetapi hanya 81,9% untuk sinyal berkualitas baik.
- 17,4% desa memiliki cakupan 4G di bawah 90%, dan 8,6% desa di bawah 50%.
- Karena desa dengan cakupan rendah umumnya sangat luas, sekitar 800 ribu km² dari 1,79 juta km² total wilayah desa (45%) belum terjangkau 4G. Desa kecil dan desa luas mendapat bobot yang sama dalam rata-rata per desa. Dalam hitungan luas, setiap kilometer persegi mendapat bobot yang sama.
- Skor prioritas pembangunan = (1 − cakupan 4G) × luas desa, yaitu luas wilayah desa yang belum terjangkau. Sepuluh desa teratas ada di Papua, Papua Barat, dan Kalimantan.

![10 desa dengan wilayah tanpa 4G terluas](docs/desa_prioritas.png)

## Keterbatasan

- **Model klasifikasi.** Label "sinyal kurang" dibuat dari cakupan 4G semua kualitas (< 90%). Fitur modelnya memuat cakupan 4G sinyal baik, yang berkorelasi 0,87 dengan sumber label. Akurasi sekitar 95% (Random Forest, Gradient Boosting, Regresi Logistik) karena itu lebih banyak mencerminkan kedekatan fitur dengan label daripada kemampuan memprediksi desa yang belum punya data sinyal. Model yang lebih bermakna butuh fitur di luar data sinyal, misalnya kepadatan penduduk, topografi, atau jarak ke menara, yang tidak tersedia di dataset ini.
- **Baris sumber.** Notebook lomba dan tabel lama disimpan untuk penelusuran. Perhitungan baru mempertahankan Faithowes di baris data pertama dan menghapus agregat tanpa ID. [Sepuluh wilayah dengan celah terluas](insights/priority.csv) berasal dari perhitungan baru.
- **Prioritas.** Perhitungan berbasis permukiman berguna untuk menilai cakupan hunian. Luas permukiman tidak sama dengan jumlah penduduk.

## Isi

| Folder | Isi |
|---|---|
| `notebooks/01_eksplorasi_cakupan_4g.ipynb` | Eksplorasi data cakupan 4G per desa |
| `notebooks/02_analisis_gradient_boosting_4g.ipynb` | Model Gradient Boosting dan visualisasi desa prioritas |
| `data/` | Tabel banyaknya desa penerima sinyal internet telepon seluler 4G (`.xlsx`) |
| `output/ringkasan_nasional.csv` | Arsip hasil awal yang masih menyertakan agregat. Gunakan insights/results.csv untuk rekap baru. |
| `laporan/` | Laporan lomba (`.docx`) |

## Menjalankan

```bash
pip install -r requirements.txt
jupyter notebook notebooks/
```
Notebook membaca data lewat `../data/`, jadi jalankan dari folder `notebooks/`.
