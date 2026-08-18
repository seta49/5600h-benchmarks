# Ryzen 5 5600H Benchmarks

Data benchmark performa laptop pribadi (ASUS VivoBook M1403QA). Tujuan repo ini: dokumentasi hasil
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
| Cinebench R23 | Lihat tabel profil di bawah | ✅ | `benchmarks/cinebench-r23.md` |
| Geekbench 7 | **1804 pts** single / **7641 pts** multi | ✅ Valid | `benchmarks/geekbench7.md` |
| CPU-Z 2.20.2 | **548 pts** single / **4265 pts** multi | ✅ Valid | `benchmarks/cpu-z.md` |

### Cinebench R23 — Profil MyASUS (Windows Best Performance + boost aggressive)

| Profil MyASUS | Multi (pts) | Single (pts) | Clock all-core | Package Power | Temp max | Perf/W |
|---|---|---|---|---|---|---|
| Whisper | 6611 | 1324 | 2759 MHz | 25.0 W (pinned) | 72°C | 264 pts/W |
| Balance | 8559 | 1331 | 3469 MHz | 42.0 W (pinned) | 88°C | 204 pts/W |
| Best Performance | 9156 | 1327 | 3703 MHz | 51.5 W (max 54) | 91°C | 178 pts/W |
| Performance + kipas angin ruangan | **9191** 🏆 | — | 3764 MHz | 53.7 W (max 54) | 90°C | 171 pts/W |

Rekor multi core: **9191 pts** (Performance mode + airflow eksternal). Semua run 0% throttle — beda skor murni dari power budget profil (25/42/54 W). Detail & log HWiNFO: `benchmarks/cinebench-r23.md`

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
