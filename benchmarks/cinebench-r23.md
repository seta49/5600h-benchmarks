# Cinebench R23 — Ryzen 5 5600H

- **Tool:** Cinebench R23 (Maxon)
- **Tanggal:** 11 Agustus 2026
- **Mode:** Default (10 menit multi core, single core)
- **CPU:** AMD Ryzen 5 5600H (6C/12T, Zen 3)

## Hasil

| Metrik | Skor |
|---|---|
| Multi Core | **8880 pts** |
| Single Core | **1327 pts** |

## Interpretasi

- **Multi 8880 pts:** berada di kisaran normal untuk 5600H di laptop consumer
  (bukan gaming high-TDP). Referensi umum 5600H dengan TDP penuh (~45W+)
  biasanya 10.000–11.000 pts — laptop ini ~80–85% dari itu, kemungkinan
  terbatas power limit/thermal chassis, bukan cacat hardware.
- **Single 1327 pts:** normal (referensi umum 1.350–1.450). Sedikit di bawah
  rata-rata karena boost single-core dibatasi power/thermal laptop.
- Kalau mau dipacu: set power plan ke *Best Performance*, pastikan ventilasi
  bersih, dan cek HWiNFO apakah ada power limit (EDC/TDC/PPT) atau thermal
  throttle saat run.

## Perbandingan SMT (6C/6T vs 6C/12T)

Tes kedua: Cinebench R23 dengan SMT dimatikan (6 core / 6 thread, via BIOS
atau Task Manager affinity).

| Mode | Multi Core | Single Core |
|---|---|---|
| 6C/12T (SMT ON) | **8880 pts** | 1327 pts |
| 6C/6T (SMT OFF) | **6612 pts** | ~sama (1327) |

Interpretasi:

- **Uplift SMT = +34%** (8880 vs 6612) — normal sampai bagus untuk Zen 3
  (kisaran umum 25–35%). Matiin SMT = kehilangan sepertiga performa multi-core.
- **Efisiensi per core:** 6T mode = 1102 pts/core, 12T mode = 740 pts/thread.
  Core fisik ~49% lebih efisien per thread — SMT mengisi idle slot, bukan
  menggandakan core.
- Single-core tidak terpengaruh SMT.
- SMT OFF biasanya cuma berguna buat: stress test murni per-core (mencari core
  tidak stabil), atau kasus tertentu yang sensitif scheduling.

## File Terkait

- Screenshot: `../screenshots/cinebench-r23-result.webp`
