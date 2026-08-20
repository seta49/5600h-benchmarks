#!/usr/bin/env python3
"""Generate grafik perbandingan benchmark laptop (M1403QA) — konsisten dgn chart FurMark.

Menghasilkan 4 chart ke screenshots/:
  1. cinebench-r23-profile-chart.png — profil MyASUS (multi skor, daya, clock)
  2. linpack-chart.png               — LinpackXtreme avg/max + numpy sweep
  3. geekbench7-chart.png            — single vs multi + band referensi
  4. cpu-z-chart.png                 — single vs multi + band referensi

Angka bersumber dari hasil benchmark tervalidasi di benchmarks/*.md & README
(untuk Cinebench R23: log HWiNFO data/r23-*.csv; skor resmi dari aplikasi).

Jalankan:  py scripts/benchmark-charts.py
"""
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "screenshots")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

TITLE_FONT = 13


def style(ax, ylabel, ymax, title):
    ax.set_title(title, fontsize=11)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, ymax)
    ax.spines[["top", "right"]].set_visible(False)


def label_bars(ax, bars, vals, fmt="{:.0f}", dy=0.0, color="black", fs=9.5, above=0.0):
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + above + dy, fmt.format(v),
                ha="center", fontsize=fs, color=color, fontweight="bold")


# ============================================================ 1) Cinebench R23
def cinebench_chart():
    profiles = ["Whisper", "Balance", "Best\nPerf", "Perf\n+Kipas"]
    multi = [6611, 8559, 9156, 9191]
    single = [1324, 1331, 1327, None]
    pkg = [25.0, 42.0, 51.5, 53.7]
    pw = [264, 204, 178, 171]
    clk = [2759, 3469, 3703, 3764]
    temp = [72, 88, 91, 90]
    C = ["#4C72B0", "#55A868", "#DD8452", "#C44E52"]
    x = range(4)

    fig, axs = plt.subplots(1, 3, figsize=(13.5, 5.0), dpi=130)
    fig.suptitle("Cinebench R23 (multi) — Profil MyASUS M1403QA", fontsize=TITLE_FONT,
                 fontweight="bold")

    ax = axs[0]
    bars = ax.bar(x, multi, color=C, width=0.6)
    for b, m in zip(bars, multi):
        ax.text(b.get_x() + b.get_width() / 2, m + 90, f"{m}", ha="center",
                fontsize=11, fontweight="bold")
    style(ax, "Skor multi (pts)", 10100, "Skor")
    ax.set_xticks(list(x)); ax.set_xticklabels(profiles)
    ax.text(0.99, 9950, "(single core 1324–1331 pts di semua profil)", fontsize=8.5,
            color="gray", ha="right")
    ax.text(3, 9600, "+39%\nWhisper→Best", ha="center", fontsize=9,
            color="#C44E52", fontweight="bold")

    ax = axs[1]
    bars = ax.bar(x, pkg, color=C, width=0.6)
    for b, (p, e) in zip(bars, zip(pkg, pw)):
        ax.text(b.get_x() + b.get_width() / 2, p + 1.2, f"{p:.0f} W", ha="center",
                fontsize=9.5, fontweight="bold")
        ax.text(b.get_x() + b.get_width() / 2, p * 0.5, f"{e} pts/W",
                ha="center", fontsize=8, color="white")
    style(ax, "Package power (W)", 62, "Daya rata-rata")
    ax.set_xticks(list(x)); ax.set_xticklabels(profiles)

    ax = axs[2]
    bars = ax.bar(x, clk, color=C, width=0.6)
    for b, (c, t) in zip(bars, zip(clk, temp)):
        ax.text(b.get_x() + b.get_width() / 2, c + 80, f"{c}", ha="center",
                fontsize=9.5, fontweight="bold")
        ax.text(b.get_x() + b.get_width() / 2, c * 0.5, f"{t}°C", ha="center",
                fontsize=8, color="white")
    style(ax, "Core clock all-core (MHz)", 4250, "Clock & temp")
    ax.set_xticks(list(x)); ax.set_xticklabels(profiles)
    ax.set_yticks([0, 1000, 2000, 3000, 4000])

    fig.subplots_adjust(left=0.05, right=0.97, top=0.86, bottom=0.13)
    out = os.path.join(OUT, "cinebench-r23-profile-chart.png")
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print("saved:", out)


# ============================================================ 2) LINPACK
def linpack_chart():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6), dpi=130)
    fig.suptitle("LINPACK — Ryzen 5 5600H (M1403QA)", fontsize=TITLE_FONT,
                 fontweight="bold")

    # kiri: LinpackXtreme avg vs max
    ax = axs[0]
    vals = [164.77, 171.75]
    labels = ["Rata-rata\n(5 run)", "Maksimum"]
    bars = ax.bar([0, 1], vals, width=0.5, color=["#4C72B0", "#55A868"])
    label_bars(ax, bars, vals, "{:.2f}", above=6)
    ax.axhline(420, color="gray", lw=1, ls="--")
    ax.text(0.03, 432, "peak teori ~420 GFLOPS", fontsize=8.5, color="gray", va="bottom")
    style(ax, "GFLOPS", 470, "LinpackXtreme 8GB · N=32000 (MKL)")
    ax.set_xticks([0, 1]); ax.set_xticklabels(labels)
    ax.text(0.5, 235, "≈40% efisiensi dari peak —\nnormal single-socket consumer",
            fontsize=8.5, color="white", ha="center",
            bbox=dict(boxstyle="round,pad=0.3", fc="gray", alpha=0.35))

    # kanan: numpy sweep
    ax = axs[1]
    N = [1000, 2000, 4000, 8000]
    gf = [46.5, 100.8, 116.3, 124.3]
    bars = ax.bar(range(4), gf, width=0.6, color="#DD8452")
    label_bars(ax, bars, gf, "{:.1f}", above=4)
    style(ax, "GFLOPS", 145, "numpy/LAPACK (sweep N)")
    ax.set_xticks(range(4)); ax.set_xticklabels([f"N={n}" for n in N])
    ax.set_yticks([0, 25, 50, 75, 100, 125])

    fig.subplots_adjust(left=0.07, right=0.97, top=0.87, bottom=0.13)
    out = os.path.join(OUT, "linpack-chart.png")
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print("saved:", out)


# ============================================================ helper: single/multi
def sc_mt_chart(fname, title, single, multi, s_range, m_range,
                s_unit="pts", m_unit="pts"):
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4), dpi=130)
    fig.suptitle(title, fontsize=TITLE_FONT, fontweight="bold")

    ax = axs[0]
    bars = ax.bar([0], [single], width=0.45, color="#4C72B0")
    label_bars(ax, bars, [single], "{:.0f}", above=30, fs=13)
    ax.axhspan(*s_range, color="#DD8452", alpha=0.18)
    ax.axhline(s_range[0], color="#DD8452", lw=0.8, ls="--")
    ax.axhline(s_range[1], color="#DD8452", lw=0.8, ls="--")
    ax.text(0.42, sum(s_range) / 2, f"kisaran\numum {s_unit}",
            fontsize=8.5, color="#C44E52", va="center")
    style(ax, f"Skor ({s_unit})", s_range[1] * 1.22, "Single core")
    ax.set_xticks([])

    ax = axs[1]
    bars = ax.bar([0], [multi], width=0.45, color="#55A868")
    label_bars(ax, bars, [multi], "{:.0f}", above=60, fs=13)
    ax.axhspan(*m_range, color="#DD8452", alpha=0.18)
    ax.axhline(m_range[0], color="#DD8452", lw=0.8, ls="--")
    ax.axhline(m_range[1], color="#DD8452", lw=0.8, ls="--")
    ax.text(0.42, sum(m_range) / 2, f"kisaran\numum {m_unit}",
            fontsize=8.5, color="#C44E52", va="center")
    style(ax, f"Skor ({m_unit})", m_range[1] * 1.20, "Multi core (12T)")
    ax.set_xticks([])

    fig.subplots_adjust(left=0.08, right=0.97, top=0.86, bottom=0.10)
    out = os.path.join(OUT, fname)
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print("saved:", out)


def main():
    cinebench_chart()
    linpack_chart()
    # Geekbench 7: single referensi 1700-1900, multi 7500-8500
    sc_mt_chart("geekbench7-chart.png", "Geekbench 7.0.0 (AVX2) — Ryzen 5 5600H",
                single=1804, multi=7641,
                s_range=(1700, 1900), m_range=(7500, 8500))
    # CPU-Z 2.20.2: single referensi 560-620, multi 4400-5000
    sc_mt_chart("cpu-z-chart.png", "CPU-Z 2.20.2 — Ryzen 5 5600H",
                single=548, multi=4265,
                s_range=(560, 620), m_range=(4400, 5000))


if __name__ == "__main__":
    main()
