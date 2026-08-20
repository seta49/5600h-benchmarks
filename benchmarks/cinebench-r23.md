# Cinebench R23 - Ryzen 5 5600H

- **Tool:** Cinebench R23 (Maxon)
- **Tanggal:** 11 Agustus 2026 (baseline) & 19 Agustus 2026 (profil MyASUS)
- **Mode:** 10 menit multi core, single core
- **CPU:** AMD Ryzen 5 5600H (6C/12T, Zen 3)

## Hasil baseline (11 Agustus)

| Metrik | Skor |
|---|---|
| Multi Core | **8880 pts** |
| Single Core | **1327 pts** |

## Interpretasi baseline

- **Multi 8880 pts:** normal untuk 5600H di laptop consumer (bukan yang
  gaming high-TDP). Referensi 5600H dengan TDP penuh (~45W+) biasanya
  10.000-11.000 pts. Laptop ini kira-kira 80-85% dari itu, kemungkinan
  ke-limit sama power/thermal chassis, bukan cacat hardware.
- **Single 1327 pts:** normal (referensi 1.350-1.450). Sedikit di bawah
  rata-rata karena boost single-core dibatesin power/thermal laptop.
- Kalau mau dipacu: set power plan ke Best Performance, pastikan ventilasi
  bersih, dan cek HWiNFO buat liat apakah ada power limit (EDC/TDC/PPT) atau
  thermal throttle pas run.

## Bandingin SMT (6C/6T vs 6C/12T)

Tes kedua: Cinebench R23 dengan SMT dimatiin (6 core / 6 thread, lewat BIOS
atau Task Manager affinity).

| Mode | Multi Core | Single Core |
|---|---|---|
| 6C/12T (SMT ON) | **8880 pts** | 1327 pts |
| 6C/6T (SMT OFF) | **6612 pts** | ~sama (1327) |

- **Naiknya SMT = +34%** (8880 vs 6612). Normal sampai bagus buat Zen 3
  (kisaran umum 25-35%). Matiin SMT berarti ilang sepertiga performa
  multi-core.
- **Efisiensi per core:** mode 6T = 1102 pts/core, mode 12T = 740 pts/thread.
  Core fisik ~49% lebih efisien per thread. SMT cuma ngisi slot kosong, bukan
  nge-gandain core.
- Single-core nggak kepengaruh SMT.
- Matiin SMT biasanya cuma kepake buat: stress test murni per-core (cari core
  yang nggak stabil), atau kasus tertentu yang sensitif scheduling.

---

# Perbandingan profil MyASUS / Armoury Crate (19 Agustus 2026)

Percobaan power-profile di laptop tipis. Setting dibuat sama di semua run
(**Windows power plan Best Performance**, **Processor performance boost mode
Aggressive**, AC), cuma profil MyASUS/Armoury Crate yang beda. Log HWiNFO
direkam tiap run, terus metrik di bawah dihitung dari window steady-state
(script: `../scripts/cinebench-r23-profil-analyze.py`, data mentah:
`../data/r23-*.csv`).

## Hasil

| Profil MyASUS | Multi (pts) | Single (pts) | MP Ratio | Clock all-core | Package Power | Temp max | vCore | Throttle |
|---|---|---|---|---|---|---|---|---|
| Whisper | **6611** | 1324 | 4.99× | 2759 MHz | **25.0 W** (pinned) | 72°C | 0.919 V | 0% |
| Balance | **8559** | 1331 | 6.43× | 3469 MHz | **42.0 W** (pinned) | 88°C | 1.094 V | 0% |
| Best Performance | **9156** | 1327 | 6.90× | 3703 MHz | 51.5 W (max 54) | 91°C | 1.170 V | 0% |
| Performance + kipas angin ruangan | **9191** | - | - | 3764 MHz | 53.7 W (max 54) | 90°C | 1.193 V | 0% |

![Perbandingan profil MyASUS - Cinebench R23 (multi)](../screenshots/cinebench-r23-profile-chart.png)

## Interpretasi

- **Profil MyASUS cuma ngatur power budget.** Keliatan dari package power
  yang ke-pin rapi: Whisper 25.0 W (min=max), Balance 42.0 W (min=max), Best
  Performance lebih longgar (~54 W max). Skor multi naik sebanding budget:
  6611 -> 8559 -> 9156. Whisper itu sama aja kayak Silent mode (25 W cap,
  2.76 GHz) yang sempet dicatat sebelumnya.
- **Nggak ada throttling sama sekali** (power 0%, thermal 0%) di semua run.
  Jadi batasannya murni dari power envelope EC MyASUS, bukan karena panas.
- **Single core hampir nggak kepengaruh profil** (1324-1331 pts, ±0.3%).
  Single thread cuma butuh ~20 W, jadi cap 25 W Whisper pun nggak
  ngehalangin. Semua profil tetep tembus boost maksimum **4242 MHz**.
  Single-core benchmark nggak ke-limit power, beda sama multi-core.
- **Skor/GHz konsisten** (2396-2472 pts/GHz di semua profil). Artinya beda
  skor murni dari frekuensi, bukan dari efisiensi CPU. CPU-nya nggak lemah,
  cuma power budget-nya yang dibatesin.
- **Kipas eksternal (percobaan):** laptop ditaruh di atas kipas angin
  ruangan, hasilnya 60 MHz lebih tinggi dari Best Performance biasa (3764 vs
  3703 MHz) tapi 4°C lebih dingin (85.6 vs 89.7°C). Airflow tambahan ngasih
  ruang thermal yang dipake boost. Dapet **9191 pts**, skor multi tertinggi
  yang pernah tercatat di laptop ini.
- **Perf/W (multi):** Whisper 264 pts/W (paling efisien), Balance
  204 pts/W, Best Performance 178 pts/W. Makin kencang makin boros per poin.
  Trade-off normal laptop tipis.

## Rekomendasi

- Kerja ringan / baterai / pengen senyap: **Whisper** (25 W, 72°C, paling
  irit).
- Harian: **Balance** (8559 pts, cuma -6.5% dari best, tapi 42 W stabil,
  88°C, tetap senyap).
- Pengen performa mentah: **Best Performance** (atau Performance + airflow
  ekstra buat pecah rekor).

## File terkait

- Screenshot: `../screenshots/cinebench-r23-bestperf-result.png`,
  `../screenshots/cinebench-r23-balance-result.png`,
  `../screenshots/cinebench-r23-whisper-result.png`,
  `../screenshots/cinebench-r23-perf-kipas-result.png`
- Log HWiNFO: `../data/r23-<profil>-<single|multi>.csv`
- Script analisis: `../scripts/cinebench-r23-profil-analyze.py`
