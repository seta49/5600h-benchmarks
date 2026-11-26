# AMD Ryzen 5 5600H Laptop Benchmarks

Personal benchmark collection, HWiNFO telemetry logs, and analysis scripts for the **ASUS VivoBook M1403QA**.

[System Specifications](#system-specifications) · [Summary](#benchmark-summary) · [Cinebench R23](#cinebench-r23) · [FurMark 2](#furmark-2-vulkan-1080p--radeon-vega-7-igpu) · [LINPACK](#linpack) · [Geekbench 7](#geekbench-7) · [CPU-Z](#cpu-z-2202) · [Repository Structure](#repository-structure)

---

## System Specifications

| Component | Details |
|---|---|
| **Model** | ASUS VivoBook M1403QA |
| **CPU** | AMD Ryzen 5 5600H (6C/12T, Zen 3, AVX2, ~4.2 GHz boost) |
| **RAM** | 16 GB DDR4-3200, dual-channel |
| **GPU** | AMD Radeon Vega 7 (integrated, no dGPU) |
| **Storage** | Intel SSDPEKNU512GZ 512 GB NVMe |
| **OS** | Windows 11 Home Single Language (Build 26200) |

---

## Benchmark Summary

| Benchmark | Result | Status | Notes |
|---|---|---|---|
| [Cinebench R23](#cinebench-r23) (Peak) | **9,191 pts** multi / 1,327 single | ✅ | Performance profile + room fan |
| [Cinebench R23](#cinebench-r23) (Best Perf) | 9,156 multi / 1,327 single | ✅ | Full profile comparison below |
| [FurMark 2](#furmark-2-vulkan-1080p--radeon-vega-7-igpu) (Vulkan, 1080p) | **785 / 784 / 764** (P/S/W) | ✅ | Perf ≈ Standard; Whisper -2.7% (~6 W lower) |
| [LINPACK](#linpack) (LinpackXtreme, 8 GB, 5×) | **164.8 GFLOPS** avg / **171.8 GFLOPS** peak | ✅ Passed | N = 32,000, 5/5 residual checks passed |
| [LINPACK](#linpack) (numpy/LAPACK) | **124.3 GFLOPS** | ✅ Passed | N = 8,000 |
| [Geekbench 7](#geekbench-7) | **1,804 pts** single / **7,641 pts** multi | ✅ Valid | Normal boot |
| [CPU-Z 2.20.2](#cpu-z-2202) | **548 pts** single / **4,265 pts** multi | ✅ Valid | [valid.x86.fr/fgm9g8](https://valid.x86.fr/fgm9g8) |

---

## Cinebench R23

### MyASUS Profiles (Windows Best Performance + Aggressive Boost)

| MyASUS Profile | Multi (pts) | Single (pts) | MP Ratio | All-Core Clock | Package Power | Max Temp | Efficiency |
|---|---:|---:|---:|---:|---:|---:|---:|
| Whisper | 6,611 | 1,324 | 4.99× | 2,759 MHz | 25.0 W (pinned) | 72 °C | 264 pts/W |
| Balanced | 8,559 | 1,331 | 6.43× | 3,469 MHz | 42.0 W (pinned) | 88 °C | 204 pts/W |
| Best Performance | 9,156 | 1,327 | 6.90× | 3,703 MHz | 51.5 W (54 W max) | 91 °C | 178 pts/W |
| Performance + Room Fan | **9,191** | — | — | 3,764 MHz | 53.7 W (54 W max) | 90 °C | 171 pts/W |

Full notes and analysis: [benchmarks/cinebench-r23.md](benchmarks/cinebench-r23.md)

![Cinebench R23 Profile Comparison](screenshots/cinebench-r23-profile-chart.png)

### Baseline (August 11, 2026 — Default Mode)

- **Multi-Core:** 8,880 pts (SMT off: 6,612 pts)
- **Single-Core:** 1,327 pts

<details>
<summary>Result screenshots (5 images)</summary>

![Cinebench R23 Best Performance](screenshots/cinebench-r23-bestperf-result.png)
![Cinebench R23 Balanced](screenshots/cinebench-r23-balance-result.png)
![Cinebench R23 Whisper](screenshots/cinebench-r23-whisper-result.png)
![Cinebench R23 Performance + Room Fan](screenshots/cinebench-r23-perf-kipas-result.png)
![Cinebench R23 Baseline](screenshots/cinebench-r23-result.webp)

</details>

---

## FurMark 2 (Vulkan, 1080p) — Radeon Vega 7 iGPU

| MyASUS Profile | Score | FPS | GPU Clock | GPU Power | Package Power | CPU Freq Limit | Max Temp |
|---|---:|---:|---|---:|---:|---:|---:|
| Performance | **785** | 13.1 | 1,800 MHz (100% at max) | 24.5 W | 30.6 W | 4,239 MHz | 64 °C |
| Standard | **784** | 13.1 | 1,800 MHz (100% at max) | 24.5 W | 30.5 W | 4,210 MHz | 64 °C |
| Whisper | **764** | 12.6 | 1,566 MHz (2.9% at max) | 17.4 W | 24.2 W | **1,531 MHz** | 65 °C |

Full notes and analysis: [benchmarks/furmark2.md](benchmarks/furmark2.md)

![FurMark 2 Mode Comparison](screenshots/furmark2-mode-comparison.png)

<details>
<summary>Result screenshots (3 images)</summary>

![FurMark 2 Performance](screenshots/furmark2-performance-result.jpeg)
![FurMark 2 Standard](screenshots/furmark2-standar-result.jpeg)
![FurMark 2 Whisper](screenshots/furmark2-whisper-result.jpeg)

</details>

---

## LINPACK

### LinpackXtreme (Extended 8 GB, 5× Runs, N = 32,000)

| Metric | Value |
|---|---|
| Average | **164.7671 GFLOPS** |
| Peak | **171.7540 GFLOPS** |
| Residual Check | PASSED (5/5) |

Full notes and analysis: [benchmarks/linpackxtreme-8gb-5x.md](benchmarks/linpackxtreme-8gb-5x.md)

![LINPACK — LinpackXtreme & numpy/LAPACK](screenshots/linpack-chart.png)

<details>
<summary>Result screenshots (2 images)</summary>

![LinpackXtreme Result](screenshots/linpackxtreme-8gb-5x-result.webp)
![LinpackXtreme Running](screenshots/linpackxtreme-8gb-5x-running.webp)

</details>

### numpy / LAPACK Sweep

Raw CSV: [results/numpy-linpack.csv](results/numpy-linpack.csv)

| Matrix Size (N) | Time (s) | GFLOPS |
|---:|---:|---:|
| 1,000 | 0.014 | 46.5 |
| 2,000 | 0.053 | 100.8 |
| 4,000 | 0.367 | 116.3 |
| 8,000 | 2.746 | **124.3** |

---

## Geekbench 7

| Metric | Score |
|---|---:|
| Single-Core | **1,804 pts** |
| Multi-Core | **7,641 pts** |

Full notes and analysis: [benchmarks/geekbench7.md](benchmarks/geekbench7.md)

![Geekbench 7 — Single vs Multi](screenshots/geekbench7-chart.png)

<details>
<summary>Result screenshot</summary>

![Geekbench 7 Result](screenshots/geekbench7-result.png)

</details>

---

## CPU-Z 2.20.2

| Metric | Score |
|---|---:|
| Single-Thread | **548 pts** |
| Multi-Thread (12T) | **4,265 pts** |

Validation: [valid.x86.fr/fgm9g8](https://valid.x86.fr/fgm9g8) · Full notes: [benchmarks/cpu-z.md](benchmarks/cpu-z.md)

![CPU-Z — Single vs Multi](screenshots/cpu-z-chart.png)

---

## Repository Structure

| Directory | Contents |
|---|---|
| [`benchmarks/`](benchmarks/) | Detailed write-ups and analysis for each benchmark |
| [`data/`](data/) | Raw telemetry logs (HWiNFO CSV logs from benchmark runs) |
| [`results/`](results/) | Structured benchmark results (CSV) |
| [`screenshots/`](screenshots/) | Benchmark charts and raw result screenshots |
| [`scripts/`](scripts/) | Reproducible benchmark and chart-generation scripts |

## License

MIT — see [LICENSE](LICENSE) for details.