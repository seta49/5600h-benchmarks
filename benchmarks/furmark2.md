# FurMark 2 - Radeon Vega iGPU (M1403QA)

- **Tool:** FurMark 2.10.2 (64-bit), API Vulkan 1.3.260
- **Preset:** P1080 (1920×1080 fullscreen, MSAA off), durasi 60 detik
- **Tanggal:** 20 Agustus 2026
- **GPU:** AMD Radeon(TM) Graphics (Vega iGPU Ryzen 5 5600H, tanpa dGPU)
- **Setting sama semua run:** Windows power plan Best Performance, Processor
  performance boost mode Aggressive (AC). Yang beda cuma profil MyASUS
  (Performance / Standar / Whisper).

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

Metrik di tabel dihitung dari window steady-state fase fur (GPU util ≥ 88%,
FPS 5-45). Idle dan transisi scene FurMark dibuang. Semua reproducible lewat
`scripts/furmark2-profil-analyze.py`.

![Perbandingan profil MyASUS - skor, daya, clock](../screenshots/furmark2-mode-comparison.png)

## Isi hasilnya

- **Performance sama Standar, bedanya nol (785 vs 784 = noise).** FurMark
  P1080 ini hampir murni GPU-bound, iGPU cuma butuh ~25 W dan total package
  ~31 W. Dua-duanya jauh di bawah batas profil (Standar 42 W, Performance
  ~54 W), jadi dua-duanya kasih GPU full 1800 MHz + ~24.5 W tanpa hambatan.
  Hasilnya identik. Sama kayak kesimpulan tes Cinebench R23: **profil MyASUS
  cuma ngatur power budget**, nggak ngubah efisiensi.

- **Whisper kena cap 25 W, tapi GPU tetep didulukan.** Di Whisper total
  package ke-pin sekitar 24 W, dan power manager tetep ngasih GPU dulu
  (~17-24 W, cuma turun 7 W dari mode lain). Yang dikorbankan justru CPU:
  frequency limit global turun drastis dari 4.2 GHz ke ~1.5 GHz, terus GPU
  clock ikut merosot ke ~1566 MHz (cuma 2.9% waktu di 1800). Eh tapi biaya
  performanya kecil banget, cuma -2.7% skor / -3.6% FPS.

- **Kenapa Whisper segini kecil dampaknya, padahal di R23 turun 23%?**
  Soalnya beda jenis beban. R23 itu CPU-only, makanya 25 W vs 54 W langsung
  kerasa. FurMark GPU-dominant, 25 W udah hampir cukup buat GPU, CPU aja cuma
  perlu ~3 W. Jadi ini kasus paling enak buat Whisper. Kalau workload-nya
  campuran (kayak game) yang butuh CPU >1.5 GHz sambil GPU makan ~24 W, salah
  satu pasti bakal dikorbankan jauh lebih parah.

- **Nggak ada throttling, suhu aman.** GPU maks cuma 64-65 °C, Tctl 72-74 °C,
  dan flag throttle power/thermal/current nggak pernah nyala. Jadi beda skor
  antar profil datengnya murni dari power envelope, bukan suhu.

- **Frame pacing mulus di semua mode.** Frame time konsisten (76-80 ms), 1%
  low nempel ke rata-rata (12.2-12.9 FPS), jadi nggak ada stutter atau hitch.

- **CPU util Whisper lebih tinggi (9.5% vs 2.5%)** itu cuma efek clock rendah.
  Kerjaan CPU yang sama jadi keliatan lebih "sibuk" dalam persen, bukan berarti
  bebannya beda.

## Kesimpulan

- Buat kerjaan yang berat di iGPU, **Performance nggak lebih bagus dari
  Standar**. Pakai Standar aja buat harian.
- **Whisper** masuk akal cuma kalau lagi prioritasin senyap/baterai dan rela
  kehilangan ~3% di scene iGPU. Hindari buat game yang CPU dan GPU-nya sama
  berat, soalnya CPU bakal kejepit di ~1.5 GHz.
- Hasil ini sekalian ngekonfirmasi model power envelope M1403QA lewat jalur
  GPU: **Whisper 25 W, Standar ~42 W, Performance ~54 W** (sebelumnya baru
  kecek lewat jalur CPU/R23).

## File terkait

- Screenshot: `../screenshots/furmark2-{performance,standar,whisper}-result.jpeg`
- Chart: `../screenshots/furmark2-mode-comparison.png`
- Log HWiNFO: `../data/furmark2-<profil>-hwinfo.csv`
- Script analisis: `../scripts/furmark2-profil-analyze.py`
  (jalanin: `py scripts/furmark2-profil-analyze.py --chart`)
