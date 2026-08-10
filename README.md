# Laptop Benchmarks

Data benchmark performa laptop pribadi. Tujuan repo ini: dokumentasi hasil
benchmark yang reproducible, lengkap dengan data mentah (log, screenshot) dan
script yang dipakai.

## Spesifikasi Laptop

| Komponen | Detail |
|---|---|
| Model | ASUS VivoBook M1403QA (thin & light, limited TDP) |
| CPU | AMD Ryzen 5 5600H (6C/12T, Zen 3, AVX2, boost ~4.2 GHz) |
| RAM | 16 GB (2×8 TEAMGROUP DDR4-3200, dual channel, shared iGPU) |
| GPU | AMD Radeon Vega 7 (iGPU, no dGPU) |
| OS | Windows 11 Home Single Language (build 26200) |
| Storage | Intel SSDPEKNU512GZ 512 GB NVMe |

## Daftar Benchmark

| Benchmark | Skor | Status | Detail |
|---|---|---|---|
| LINPACK (LinpackXtreme, profil 8GB, 5×) | **164.8 GFLOPS** avg / **171.8 GFLOPS** max | ✅ Passed | N=32000, residual check 5/5 lolos. `benchmarks/linpackxtreme-8gb-5x.md` |
| LINPACK (numpy/LAPACK, N=8000) | **124.3 GFLOPS** | ✅ Passed | `results/numpy-linpack.csv` |
| Cinebench R23 | **8880 pts** multi / **1327 pts** single | ✅ | `benchmarks/cinebench-r23.md` |
| Geekbench 7 | **1804 pts** single / **7641 pts** multi | ✅ Valid | `benchmarks/geekbench7.md` |
| CPU-Z 2.20.2 | **548 pts** single / **4265 pts** multi | ✅ Valid | `benchmarks/cpu-z.md` |

## Cara Menjalankan

### LINPACK numpy (butuh Python + numpy)

```bash
py scripts/linpack_bench.py
```

Menjalankan LU decomposition (solve `Ax = b`) untuk ukuran matriks
1000–8000, menghitung GFLOPS = 2/3 × N³ / waktu.

### LinpackXtreme

Download LinpackXtreme, pilih profil (Quick 2GB / Standard 3GB / Extended
8GB), tentukan jumlah run (1–5). Hasil diverifikasi lewat residual check.

## Struktur

- `benchmarks/` — ringkasan hasil tiap benchmark
- `data/` — log mentah (contoh: log HWiNFO selama run)
- `results/` — hasil terstruktur (CSV)
- `screenshots/` — bukti visual hasil benchmark
- `scripts/` — script benchmark yang bisa dijalankan ulang

## Catatan

- Semua benchmark dijalankan dalam kondisi idle (tidak ada aplikasi berat lain).
- Skor LINPACK = performa floating-point murni; efisiensi ~40% dari peak
  teoritis CPU (~420 GFLOPS) adalah normal untuk LINPACK single-socket.
