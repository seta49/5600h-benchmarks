# CPU-Z Benchmark — Ryzen 5 5600H

- **Tool:** CPU-Z 2.20.2 (64-bit)
- **Tanggal:** 11 Agustus 2026
- **Validasi:** https://valid.x86.fr/fgm9g8
- **Status:** Valid

## Hasil

| Metrik | Skor |
|---|---|
| Single-Thread | **548 pts** |
| Multi-Thread (12T) | **4265 pts** |

![CPU-Z — single vs multi](../screenshots/cpu-z-chart.png)

## Info Hardware (dari dump validasi)

| Komponen | Detail |
|---|---|
| CPU saat bench | 3966 MHz (39.75× × 99.8 MHz), Cezanne CZN-A0, 7nm |
| Vcore / TDP | 1.188 V / 45 W |
| Temp saat bench | 86.4 °C |
| RAM | 16 GB dual channel DDR4-3194 (2×8 TEAMGROUP SD4-3200), timing 22-22-22-52-74 |
| SSD | Intel SSDPEKNU512GZ 512 GB NVMe |
| BIOS | M1403QA.312 (11 Okt 2023) |
| Monitor | Xiaomi Mi 24" 1920×1080 @ 48–200 Hz |
| OS | Windows 11 Home Single Language |

## Interpretasi

- **Single 548 / multi 4265:** kisaran normal bawah untuk 5600H (referensi umum
  single ~560–620, multi ~4400–5000 di chassis gaming). Konsisten dengan
  Cinebench R23 (8880) & Geekbench 7 (7641) — laptop ini power-limited oleh
  desain VivoBook tipis.
- **Temp 86.4 °C** saat bench masih aman (Tjmax 5600H = 105 °C).
- **BIOS 2023** lumayan tua — update BIOS berpotensi memperbaiki perilaku
  boost/performa (opsional).

## File Terkait

- Halaman validasi publik: https://valid.x86.fr/fgm9g8 (bisa dipakai buat
  cross-check di mana aja)
