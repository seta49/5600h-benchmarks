#!/usr/bin/env python3
"""FurMark 2 — Analisis perbandingan profil MyASUS (Performance / Standar / Whisper).

Baca log HWiNFO (data/furmark2-<profil>-hwinfo.csv), hitung statistik window
steady-state fase "fur" (GPU util >= 88% & FPS 5-45, membuang idle & transisi
scene FurMark), lalu:
  - cetak tabel ringkas ke stdout
  - (opsional, --chart) simpan grafik perbandingan ke screenshots/.

Kolom diindeks per posisi header HWiNFO (229 kolom). Jalankan:
  py scripts/furmark2-profil-analyze.py --chart
"""
import csv
import statistics as st
import sys
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# kolom penting (indeks tetap dari header HWiNFO)
COLS = dict(
    t=1,
    freq_limit=142,   # CPU Frequency Limit - Global [MHz]
    pkg=126,          # CPU Package Power [W]
    core_pwr=134,     # CPU Core Power (SVI2 TFN) [W]
    soc_pwr=135,      # CPU SoC Power (SVI2 TFN) [W]
    g_pwr=173,        # GPU Core Power (VDDCR_GFX) [W]
    g_clk=174,        # GPU Clock [MHz]
    g_eff=175,        # GPU Clock (Effective) [MHz]
    g_util=179,       # GPU Utilization [%]
    thr_p=191, thr_t=192, thr_c=193,  # throttle reasons
    fps=194,          # Framerate [FPS]
    fps_p_avg=200,    # Framerate Presented (avg) [FPS]
    fps_p_1low=204,   # Framerate Presented (1% low) [FPS]
    ft_p_avg=210,     # Frame Time Presented (avg) [ms]
    g_temp=171,       # GPU Temperature [°C]
    tctl=107,         # CPU (Tctl/Tdie) [°C]
    cpu_util=54,      # Total CPU Usage [%]
)

PROFILES = [
    ("Performance", "furmark2-performance-hwinfo.csv"),
    ("Standar",     "furmark2-standar-hwinfo.csv"),
    ("Whisper",     "furmark2-whisper-hwinfo.csv"),
]


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def load(path):
    rows = []
    with open(path, "r", encoding="cp1252", errors="replace") as f:
        rdr = csv.reader(f)
        next(rdr)
        for r in rdr:
            if len(r) < 229:
                r = r + [""] * (229 - len(r))
            rows.append({k: num(r[v]) for k, v in COLS.items()})
    return rows


def fur_window(rows):
    """Fase fur stabil: GPU util >= 88% & 5 <= FPS <= 45 (buang idle/transisi)."""
    return [d for d in rows if (d["g_util"] or 0) >= 88
            and d["fps"] and 5 <= d["fps"] <= 45]


def stats(win):
    def col(k):
        return [d[k] for d in win if d.get(k) is not None]

    ft = col("ft_p_avg")
    fps_p = col("fps_p_avg")
    fps_1low = col("fps_p_1low")
    return {
        "fps": st.mean(fps_p) if fps_p else None,
        "fps_1low": st.mean(fps_1low) if fps_1low else None,
        "frametime": st.mean(ft) if ft else None,
        "g_pwr": st.mean(col("g_pwr")),
        "g_pwr_max": max(col("g_pwr")),
        "g_clk": st.mean(col("g_clk")),
        "g_eff": st.mean(col("g_eff")),
        "pct_maxclk": 100.0 * sum(1 for d in win if (d["g_clk"] or 0) >= 1790) / max(len(win), 1),
        "pkg": st.mean(col("pkg")),
        "pkg_max": max(col("pkg")),
        "freq_limit": st.mean(col("freq_limit")),
        "g_temp": st.mean(col("g_temp")),
        "g_temp_max": max(col("g_temp")),
        "tctl": st.mean(col("tctl")),
        "tctl_max": max(col("tctl")),
        "cpu_util": st.mean(col("cpu_util")),
        "throttle": sum(1 for d in win if d["thr_p"] == 1 or d["thr_t"] == 1 or d["thr_c"] == 1),
    }


def main():
    res = {}
    for name, fname in PROFILES:
        path = os.path.join(REPO, "data", fname)
        res[name] = stats(fur_window(load(path)))

    hdr = f"{'Metrik':<28}" + "".join(f"{n:>14}" for n, _ in PROFILES)
    print(hdr)
    print("-" * len(hdr))
    rows = [
        ("FPS presented (avg)", "{:.2f}"),
        ("FPS 1% low", "{:.2f}"),
        ("Frame time (ms)", "{:.2f}"),
        ("GPU clock mean (MHz)", "{:.0f}"),
        ("% waktu GPU @1800 MHz", "{:.1f}"),
        ("GPU power mean (W)", "{:.1f}"),
        ("GPU power max (W)", "{:.0f}"),
        ("Package power mean (W)", "{:.1f}"),
        ("Package power max (W)", "{:.0f}"),
        ("CPU freq limit mean (MHz)", "{:.0f}"),
        ("GPU temp mean (°C)", "{:.1f}"),
        ("GPU temp max (°C)", "{:.0f}"),
        ("Tctl mean (°C)", "{:.1f}"),
        ("Tctl max (°C)", "{:.0f}"),
        ("CPU util (%)", "{:.1f}"),
        ("Baris throttle (0=bersih)", "{}"),
    ]
    for label, fmt in rows:
        line = f"{label:<28}"
        for n, _ in PROFILES:
            key = LABEL2KEY.get(label, label)
            v = res[n][key]
            line += f"{fmt.format(v) if v is not None else '—':>14}"
        print(line)

    if "--chart" in sys.argv:
        make_chart(res)


LABEL2KEY = {
    "FPS presented (avg)": "fps",
    "FPS 1% low": "fps_1low",
    "Frame time (ms)": "frametime",
    "GPU clock mean (MHz)": "g_clk",
    "% waktu GPU @1800 MHz": "pct_maxclk",
    "GPU power mean (W)": "g_pwr",
    "GPU power max (W)": "g_pwr_max",
    "Package power mean (W)": "pkg",
    "Package power max (W)": "pkg_max",
    "CPU freq limit mean (MHz)": "freq_limit",
    "GPU temp mean (°C)": "g_temp",
    "GPU temp max (°C)": "g_temp_max",
    "Tctl mean (°C)": "tctl",
    "Tctl max (°C)": "tctl_max",
    "CPU util (%)": "cpu_util",
    "Baris throttle (0=bersih)": "throttle",
}


def make_chart(res):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    names = list(res.keys())
    scores = [785, 784, 764]          # skor resmi FurMark 2 (fase 60 s)
    fs = [res[n]["fps"] for n in names]
    pkgs = [res[n]["pkg"] for n in names]
    gps = [res[n]["g_pwr"] for n in names]
    clk = [res[n]["g_clk"] for n in names]
    fl = [res[n]["freq_limit"] for n in names]
    pct = [res[n]["pct_maxclk"] for n in names]

    C = ["#4C72B0", "#55A868", "#C44E52"]  # biru, hijau, merah
    x = range(3)

    fig, axs = plt.subplots(1, 3, figsize=(13.5, 5.0), dpi=130)
    fig.suptitle("FurMark 2 (P1080, Vulkan) — Profil MyASUS M1403QA",
                 fontsize=13, fontweight="bold")

    # 1) Skor
    ax = axs[0]
    bars = ax.bar(x, scores, color=C, width=0.55)
    for i, (s, f) in enumerate(zip(scores, fs)):
        ax.text(i, s + 6, str(s), ha="center", fontsize=13, fontweight="bold")
        ax.text(i, s * 0.72, f"{f:.1f} FPS", ha="center", color="white", fontsize=9)
    ax.text(2, 812, "-2.7% vs Standar", ha="center", fontsize=9,
            color="#C44E52", fontweight="bold")
    ax.set_title("Skor & FPS", fontsize=11)
    ax.set_xticks(list(x)); ax.set_xticklabels(names)
    ax.set_ylabel("Score (pts)")
    ax.set_ylim(0, 870)
    ax.spines[["top", "right"]].set_visible(False)

    # 2) Daya
    ax = axs[1]
    w = 0.35
    b1 = ax.bar([i - w / 2 for i in x], pkgs, w, label="Package", color="#4C72B0")
    b2 = ax.bar([i + w / 2 for i in x], gps, w, label="GPU (VDDCR_GFX)", color="#DD8452")
    for i, v in enumerate(pkgs):
        ax.text(i - w / 2, v + 0.6, f"{v:.1f}", ha="center", fontsize=9)
    for i, v in enumerate(gps):
        ax.text(i + w / 2, v + 0.6, f"{v:.1f}", ha="center", fontsize=9)
    ax.set_title("Daya rata-rata (W)", fontsize=11)
    ax.set_xticks(list(x)); ax.set_xticklabels(names)
    ax.legend(frameon=False)
    ax.set_ylim(0, 36)
    ax.spines[["top", "right"]].set_visible(False)

    # 3) Clock & % waktu di max
    ax = axs[2]
    b1 = ax.bar([i - w / 2 for i in x], clk, w, label="GPU clock (mean)", color="#55A868")
    b2 = ax.bar([i + w / 2 for i in x], fl, w, label="CPU freq limit (mean)", color="#8172B3")
    for i, (c, p) in enumerate(zip(clk, pct)):
        ax.text(i - w / 2, c + 80, f"{c:.0f}", ha="center", fontsize=8.5)
        # angka hijau di atas = % waktu GPU di clock maks 1800 MHz
        ax.text(i, 4660, f"{p:.0f}%", ha="center", fontsize=10, color="#2a7d32",
                fontweight="bold")
    for i, l in enumerate(fl):
        ax.text(i + w / 2, l + 80, f"{l:.0f}", ha="center", fontsize=8.5)
    ax.axhline(1800, color="gray", lw=0.8, ls=":")
    ax.text(2.47, 1880, "max GFX 1800", fontsize=7.5, color="gray", ha="right")
    ax.set_title("Clock (MHz) · % waktu @1800 MHz", fontsize=11)
    ax.set_xticks(list(x)); ax.set_xticklabels(names)
    ax.legend(fontsize=9, loc="upper center", bbox_to_anchor=(0.5, -0.13),
              ncol=2, frameon=False)
    ax.set_ylim(0, 4800); ax.set_yticks([0, 1000, 2000, 3000, 4000, 4500])
    ax.spines[["top", "right"]].set_visible(False)

    fig.subplots_adjust(left=0.05, right=0.97, top=0.86, bottom=0.22)
    out = os.path.join(REPO, "screenshots", "furmark2-mode-comparison.png")
    fig.savefig(out, bbox_inches="tight")
    print("\nChart tersimpan:", out)


if __name__ == "__main__":
    main()
