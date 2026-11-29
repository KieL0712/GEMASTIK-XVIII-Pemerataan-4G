# Pemerataan Sinyal 4G di Indonesia (GEMASTIK XVIII, Penambangan Data)

Analisis kesenjangan cakupan sinyal 4G tingkat desa di Indonesia dengan Gradient Boosting, untuk babak 2 lomba Penambangan Data GEMASTIK XVIII.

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

## Catatan

Draf dan percobaan lain disimpan di `_arsip/` dan tidak ikut ke repo.
