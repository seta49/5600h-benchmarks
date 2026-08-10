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

## File Terkait

- Screenshot: `../screenshots/cinebench-r23-result.webp`
