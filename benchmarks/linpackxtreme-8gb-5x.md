# LinpackXtreme — Extended 8GB, 5× Run

- **Tool:** LinpackXtreme v1.1.8 (berbasis Intel MKL LINPACK)
- **Tanggal:** 11 Agustus 2026
- **Profil:** Extended 8GB, 5× run
- **Problem size:** N = 32000
- **Durasi:** ±10–15 menit (5 run × ~127–134 detik)

## Hasil

| Metrik | Nilai |
|---|---|
| Rata-rata | 164.7671 GFLOPS |
| Maksimum | 171.7540 GFLOPS |
| Residual check | PASSED (5/5) |

**numpy/LAPACK (sweep N):** N=8000 → **124.3 GFLOPS** (detail: `../results/numpy-linpack.csv`).

![LINPACK — LinpackXtreme & numpy/LAPACK](../screenshots/linpack-chart.png)

## Interpretasi

- **Stabilitas:** 5 run berturut-turut lolos residual check → CPU, RAM, dan
  memory controller stabil di beban maksimal. Profil 8GB adalah stress test
  terberat di tool ini.
- **Beban RAM:** selama run, physical memory terpakai ±13.5–13.7 GB dari 16 GB
  (load 85–87%) — tight tapi tidak swap parah (page file < 3%).
- **Thermal/clock:** core clock bertahan di 3.0–4.0 GHz sepanjang run,
  tanpa throttle parah.
- **Efisiensi:** 165 GFLOPS dari peak teoritis ~420 GFLOPS (6C × 4.2 GHz ×
  16 FLOP/cycle AVX2) ≈ 40% — normal untuk LINPACK single-socket consumer.

## File Terkait

- Log HWiNFO selama run: `../data/linpackxtreme-8gb-5x-hwinfo-log.csv`
- Screenshot hasil: `../screenshots/linpackxtreme-8gb-5x-result.webp`
- Screenshot saat berjalan: `../screenshots/linpackxtreme-8gb-5x-running.webp`
