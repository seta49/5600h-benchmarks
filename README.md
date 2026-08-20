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

## Ringkasan Semua Benchmark

| Benchmark | Hasil | Status | Detail |
|---|---|---|---|
| Cinebench R23 (rekor) | **9191 pts** multi / 1327 pts single | ✅ | Profil Performance + kipas angin ruangan |
| Cinebench R23 (Best Perf) | 9156 / 1327 | ✅ | Tabel profil lengkap di bawah |
| FurMark 2 (Vulkan, 1080p) | **785 / 784 / 764** pts (P/S/W) | ✅ | Perf≈Standar, Whisper -2.7% (cuma -6 W) |
| LINPACK (LinpackXtreme, 8GB, 5×) | **164.8 GFLOPS** avg / **171.8 GFLOPS** max | ✅ Passed | N=32000, residual 5/5 |
| LINPACK (numpy/LAPACK) | **124.3 GFLOPS** | ✅ Passed | N=8000 |
| Geekbench 7 | **1804 pts** single / **7641 pts** multi | ✅ Valid | boot normal |
| CPU-Z 2.20.2 | **548 pts** single / **4265 pts** multi | ✅ Valid | valid.x86.fr/fgm9g8 |

---

## Cinebench R23

### Profil MyASUS (Windows Best Performance + boost aggressive)

| Profil MyASUS | Multi (pts) | Single (pts) | MP Ratio | Clock all-core | Package Power | Temp max | Perf/W |
|---|---|---|---|---|---|---|---|
| Whisper | 6611 | 1324 | 4.99× | 2759 MHz | 25.0 W (pinned) | 72°C | 264 pts/W |
| Balance | 8559 | 1331 | 6.43× | 3469 MHz | 42.0 W (pinned) | 88°C | 204 pts/W |
| Best Performance | 9156 | 1327 | 6.90× | 3703 MHz | 51.5 W (max 54) | 91°C | 178 pts/W |
| Performance + kipas angin ruangan | **9191** 🏆 | — | — | 3764 MHz | 53.7 W (max 54) | 90°C | 171 pts/W |

Semua run 0% throttle — beda skor murni dari power budget profil (25/42/54 W). Detail & log HWiNFO: `benchmarks/cinebench-r23.md`

![Cinebench R23 perbandingan profil](screenshots/cinebench-r23-profile-chart.png)

### Baseline (11 Agustus, mode default): 8880 pts multi / 1327 pts single — SMT OFF: 6612 pts

![Cinebench R23 Best Performance](screenshots/cinebench-r23-bestperf-result.png)
![Cinebench R23 Balance](screenshots/cinebench-r23-balance-result.png)
![Cinebench R23 Whisper](screenshots/cinebench-r23-whisper-result.png)
![Cinebench R23 Performance + kipas](screenshots/cinebench-r23-perf-kipas-result.png)
![Cinebench R23 baseline](screenshots/cinebench-r23-result.webp)

---

## FurMark 2 (Vulkan, 1080p) — Vega iGPU

Tes profil MyASUS di beban GPU-bound (iGPU, tanpa dGPU). Setting konstan:
Windows Best Performance + boost aggressive; cuma profil MyASUS yang berubah.
FurMark 2.10.2, preset P1080 (1920×1080, MSAA off), 60 detik, Vulkan.

| Profil MyASUS | Skor | FPS | GPU clock | GPU power | Package | CPU freq limit | Temp max |
|---|---|---|---|---|---|---|---|
| Performance | **785** | 13.1 | 1800 MHz (100% waktu) | 24.5 W | 30.6 W | 4239 MHz | 64 °C |
| Standar | **784** | 13.1 | 1800 MHz (100% waktu) | 24.5 W | 30.5 W | 4210 MHz | 64 °C |
| Whisper | **764** | 12.6 | 1566 MHz (2.9% waktu) | 17.4 W | 24.2 W | **1531 MHz** | 65 °C |

FurMark P1080 hampir murni GPU-bound: iGPU cuma butuh ~25 W, jadi Performance
dan Standar hasilnya identik (785 vs 784 = noise). Whisper memotong budget ke
25 W — GPU tetap diprioritasin, tapi CPU ke-tongkrong ke ~1.5 GHz dan GFX
clock merosot; biaya performanya cuma -2.7%. Kontras dengan R23 (CPU-only)
yang turun 23% di Whisper. Nol throttle di semua mode. Detail & log HWiNFO:
`benchmarks/furmark2.md`, chart perbandingan di bawah.

![FurMark 2 perbandingan profil](screenshots/furmark2-mode-comparison.png)
![FurMark 2 Performance](screenshots/furmark2-performance-result.jpeg)
![FurMark 2 Standar](screenshots/furmark2-standar-result.jpeg)
![FurMark 2 Whisper](screenshots/furmark2-whisper-result.jpeg)

---

## LINPACK

### LinpackXtreme (Extended 8GB, 5× run, N=32000)

| Metrik | Nilai |
|---|---|
| Rata-rata | 164.7671 GFLOPS |
| Maksimum | 171.7540 GFLOPS |
| Residual check | PASSED (5/5) |

~165 GFLOPS dari peak teoritis ~420 GFLOPS ≈ 40% efisiensi — normal untuk LINPACK single-socket consumer.
RAM kepakai ±13.5–13.7 GB dari 16 GB (load 85–87%), no parah swap.

![LINPACK — LinpackXtreme & numpy/LAPACK](screenshots/linpack-chart.png)

![LinpackXtreme hasil](screenshots/linpackxtreme-8gb-5x-result.webp)
![LinpackXtreme sedang berjalan](screenshots/linpackxtreme-8gb-5x-running.webp)

### LINPACK numpy/LAPACK

| N | Time (s) | GFLOPS |
|---|---|---|
| 1000 | 0.014 | 46.5 |
| 2000 | 0.053 | 100.8 |
| 4000 | 0.367 | 116.3 |
| 8000 | 2.746 | **124.3** |

---

## Geekbench 7

| Metrik | Skor |
|---|---|
| Single Core | **1804 pts** |
| Multi Core | **7641 pts** |

Single 1804 pts sehat (referensi umum 1.700–1.900) — single-core boost normal.
Multi 7641 pts normal untuk thin & light (referensi 7.500–8.500 tergantung TDP).

![Geekbench 7 — single vs multi](screenshots/geekbench7-chart.png)
![Geekbench 7 hasil](screenshots/geekbench7-result.png)

---

## CPU-Z 2.20.2

| Metrik | Skor |
|---|---|
| Single-Thread | **548 pts** |
| Multi-Thread (12T) | **4265 pts** |

![CPU-Z — single vs multi](screenshots/cpu-z-chart.png)

Validasi publik: https://valid.x86.fr/fgm9g8 — dump hardware: CPU 3966 MHz, RAM 2×8
TEAMGROUP DDR4-3194, BIOS M1403QA.312, SSD Intel SSDPEKNU512GZ.

---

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
- Laptop thin & light (VivoBook M1403QA) = power-limited oleh desain chassis;
  skor di bawah laptop gaming high-TDP itu NORMAL, bukan cacat hardware.