# FurMark 2 — Radeon Vega iGPU (M1403QA)

- **Tool:** FurMark 2.10.2 (64-bit) — API **Vulkan 1.3.260**
- **Preset:** P1080 (1920×1080 fullscreen, MSAA off), durasi 60 detik
- **Tanggal:** 20 Agustus 2026
- **GPU:** AMD Radeon(TM) Graphics — Vega iGPU Ryzen 5 5600H (tanpa dGPU)
- **Setting konstan semua run:** Windows power plan = Best Performance,
  Processor performance boost mode = Aggressive (AC) — satu-satunya variabel
  adalah profil MyASUS (Performance / Standar / Whisper)

## Hasil

| Metrik | Performance | Standar | Whisper |
|---|---:|---:|---:|
| **Skor** | **785** | **784** | **764** |
| FPS (di layar FurMark) | 13 | 13 | 12 |
| FPS presented (avg, log HWiNFO) | 13.08 | 13.06 | 12.60 |
| FPS 1% low | 12.91 | 12.80 | 12.23 |
| Frame time (ms) | 76.5 | 76.6 | 79.4 |
| GPU clock mean (MHz) | 1800 | 1800 | **1566** |
| % waktu GPU di 1800 MHz | 100% | 100% | **2.9%** |
| GPU power mean (W) | 24.5 | 24.5 | **17.4** |
| GPU power max (W) | 37 | 36 | 24 |
| CPU Package Power mean (W) | 30.6 | 30.5 | **24.2** |
| CPU Package Power max (W) | 33 | 40 | 29 |
| CPU freq limit global mean (MHz) | 4239 | 4210 | **1531** |
| GPU temp mean / max (°C) | 61.6 / 64 | 62.5 / 64 | 63.8 / 65 |
| Tctl mean / max (°C) | 71.0 / 73 | 72.7 / 74 | 70.8 / 72 |
| CPU util mean (%) | 2.5 | 3.4 | 9.5 |
| Throttle (power/thermal/current) | 0 | 0 | 0 |

Semua metrik dihitung dari **window steady-state fase fur** (GPU util ≥ 88%,
FPS 5–45; idle & transisi scene FurMark dibuang) dari log HWiNFO per run —
reproducible lewat `scripts/furmark2-profil-analyze.py`.

![Perbandingan profil MyASUS — skor, daya, clock](../screenshots/furmark2-mode-comparison.png)

## Interpretasi

- **Performance ≈ Standar, bedanya nol (785 vs 784 = noise 0.1%).** FurMark
  P1080 hampir murni GPU-bound dan iGPU cuma butuh ~25 W (total package
  ~31 W) — jauh di bawah envelope kedua profil (Standar 42 W, Performance
  ~54 W). Karena cap-nya nggak kesentuh, keduanya kasih GPU full 1800 MHz +
  ~24.5 W tanpa hambatan → hasil identik. Konsisten dengan kesimpulan tes
  Cinebench R23 sebelumnya: **profil MyASUS cuma nentuin power envelope**.

- **Whisper = mekanisme budget 25 W, tapi GPU tetap diprioritasin.** Di
  Whisper total package ke-pin ~24 W, dan power manager masih ngasih GPU dulu
  (~17–24 W, cuma turun 7 W dari mode lain). Yang dikorbankan justru CPU:
  *frequency limit global turun drastis dari 4.2 GHz ke ~1.5 GHz*, dan GPU
  clock ikut merosot ke ~1566 MHz (hanya 2.9% waktu di 1800). Namun biaya
  performanya kecil: **-2.7% skor / -3.6% FPS** — cukup mengejutkan kecil.

- **Kenapa hukuman Whisper cuma 3%, padahal di Cinebench R23 turun 23%?**
  Karena distribusi beban. R23 = CPU-only → 25 W vs 54 W langsung terasa
  (−23%). FurMark = GPU-dominant → 25 W itu hampir cukup untuk GPU, CPU cuma
  butuh ~3 W. Ini kasus *best-case* untuk Whisper: begitu workload campuran
  (game) butuh CPU >1.5 GHz sambil GPU makan ~24 W, salah satu bakal
  dikorbankan jauh lebih parah.

- **Nol throttling, termal sehat.** GPU maks cuma 64–65 °C, Tctl 72–74 °C,
  dan flag throttle power/thermal/current semuanya nggak pernah aktif. Jadi
  beda skor antar profil **murni dari power envelope**, bukan suhu.

- **Frame pacing mulus di semua mode.** Frame time konsisten (76–80 ms),
  1% low rapat ke rata-rata (12.2–12.9 FPS) → nggak ada stutter/hitch.

- **CPU util Whisper lebih tinggi (9.5% vs 2.5%)** — artefak clock rendah:
  kerja CPU yang sama jadi terlihat "lebih sibuk" persentasenya, bukan berarti
  beban CPU beda.

## Rekomendasi

- **Performance nggak perlu dipakai buat kerja iGPU-heavy** — identik dengan
  Standar. Pakai Standar sebagai daily driver.
- **Whisper cuma berguna** kalau prioritas senyap/baterai dan tega nerima
  ~3% loss di scene iGPU — hindari untuk game yang CPU+GPU-nya sama-sama
  berat (CPU bakal ke-tongkrong di ~1.5 GHz).
- Hasil ini sekaligus ngekonfirmasi model envelope M1403QA lewat jalur GPU:
  **Whisper 25 W, Standar ~42 W, Performance ~54 W** (sebelumnya baru
  terkonfirmasi lewat jalur CPU/R23).

## File Terkait

- Screenshot: `../screenshots/furmark2-{performance,standar,whisper}-result.jpeg`
- Chart: `../screenshots/furmark2-mode-comparison.png`
- Log HWiNFO: `../data/furmark2-<profil>-hwinfo.csv`
- Script analisis (reproducible): `../scripts/furmark2-profil-analyze.py`
  (`py scripts/furmark2-profil-analyze.py --chart`)
