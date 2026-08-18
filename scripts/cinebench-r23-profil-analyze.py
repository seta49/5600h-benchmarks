#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Analisis Cinebench R23 dari log HWiNFO (cp1252, LF) - 2 run: multi & single core.
Window: multi -> Core Clocks(avg) >= 3600; single -> Max CPU/Thread Usage >= 90.
"""
import csv, io, statistics as st
from datetime import datetime

FILES = {
    "PERF+KIPAS MULTI (9191 pts)": r"C:\Users\athai\Downloads\KIpas tambahan2 - MyAsus Performance mode, Windows Best Performance, Processor performance boost mode aggresive at guaranteed - Multi core.CSV",
}
SCORE = {"PERF+KIPAS MULTI (9191 pts)": 9191}

def load(path):
    raw = open(path, "rb").read()
    text = raw.decode("cp1252", errors="replace")
    rows = list(csv.DictReader(io.StringIO(text)))
    return [r for r in rows if (r.get("Time") or "").strip()]

def col(rows, name):
    out = []
    for row in rows:
        v = (row.get(name) or "").strip().replace(",", "")
        try:
            out.append(float(v))
        except ValueError:
            out.append(None)
    return out

def avg(vals):
    f = [v for v in vals if v is not None]
    return st.mean(f) if f else float("nan")

def mx(vals):
    f = [v for v in vals if v is not None]
    return max(f) if f else float("nan")

def parse_time(row):
    for fmt in ("%d.%m.%Y %H:%M:%S.%f", "%H:%M:%S.%f", "%H:%M:%S"):
        try:
            return datetime.strptime(row["Time"].strip(), fmt)
        except ValueError:
            continue
    return None

def pct_near_max(vals, frac=0.95):
    """% sampel yang clock-nya >= frac * max clock (ukuran seberapa lama boost dipegang)."""
    m = mx(vals)
    if not m:
        return float("nan")
    return 100 * sum(1 for v in vals if v is not None and v >= frac * m) / len(vals)

for tag, path in FILES.items():
    rows = load(path)
    clk_avg = col(rows, "Core Clocks (avg) [MHz]")
    thr_use = col(rows, "Max CPU/Thread Usage [%]")
    tot_use = col(rows, "Total CPU Usage [%]")
    core_cols = {}
    for i in range(6):
        cands = [h for h in rows[0].keys() if h.startswith(f"Core {i} Clock") and "Effective" not in h and "avg" not in h.lower()]
        core_cols[i] = cands[0] if cands else None
    def rowmax_clk(r):
        vals = []
        for i in range(6):
            v = (r.get(core_cols[i]) or "").strip().replace(",", "")
            try: vals.append(float(v))
            except ValueError: pass
        return max(vals) if vals else None

    if "MULTI" in tag:
        idx = [i for i, c in enumerate(clk_avg) if c is not None and c >= 3600.0]
        rule = "Core Clocks >= 3600 MHz"
        if len(idx) < 6:  # profil low-power (Balance/Whisper/Silent) — clock steady < 3.6
            idx = [i for i, u in enumerate(tot_use) if u is not None and u >= 90.0]
            rule = "Total CPU Usage >= 90% (fallback low-power)"
    else:
        rmc = [rowmax_clk(r) for r in rows]
        idx = [i for i, v in enumerate(rmc) if v is not None and v >= 4000.0]
        rule = "per-core max clock >= 4000 MHz"
    if len(idx) < 6:
        print(f"=== {tag}: window < 6 baris ({len(idx)}) — rule {rule} gagal"); continue
    idx = idx[2:-2]
    win = rows[idx[0]:idx[-1] + 1]
    t0, t1 = parse_time(win[0]), parse_time(win[-1])
    dur = (t1 - t0).total_seconds() + 2.0

    def wa(c): return avg(col(win, c))
    def wm(c): return mx(col(win, c))

    charge = []
    for r in win:
        v = (r.get("Charge Rate [W]") or "").strip()
        try: charge.append(float(v))
        except ValueError: pass
    battery = bool(charge) and max(charge) < 0
    if bool(charge) and max(charge) == 0:
        batt_str = "AC (sensor charge rate 0.0 W — nggak kebaca)"
    else:
        batt_str = "BATERAI" if battery else "AC"
    chglvl = avg(col(win, "Charge Level [%]"))

    per_core_max = {f"Core {i} Clock": wm(f"Core {i} Clock (perf #1/2) [MHz]") for i in range(6)}
    # normalisasi nama kolom per-core yang beda-beda suffix
    core_max = []
    for i in range(6):
        cands = [h for h in win[0].keys() if h.startswith(f"Core {i} Clock") and "Effective" not in h and "avg" not in h.lower()]
        vals = col(win, cands[0]) if cands else []
        core_max.append((i, mx(vals)))

    r = {
        "durs": dur, "clk": wa("Core Clocks (avg) [MHz]"), "clkmax": wm("Core Clocks (avg) [MHz]"),
        "eff": wa("Core Effective Clocks (avg) [MHz]"),
        "pkg": wa("CPU Package Power [W]"), "pkgmax": wm("CPU Package Power [W]"),
        "corep": wa("CPU Core Power (SVI2 TFN) [W]"),
        "temp": wa("Core Temperatures (avg) [°C]"), "tmax": wm("Core Temperatures (avg) [°C]"),
        "vcore": wa("CPU Core Voltage (SVI2 TFN) [V]"),
        "edc": wa("CPU EDC [A]"), "tdc": wa("CPU TDC [A]"),
        "lim": wa("Frequency Limit - Global [MHz]"),
        "thr": sum(1 for t in col(win, "Throttle Reason - Power [Yes/No]") if str(t).lower().startswith("y")) / len(win),
        "thrth": sum(1 for t in col(win, "Throttle Reason - Thermal [Yes/No]") if str(t).lower().startswith("y")) / len(win),
        "gpu": wa("GPU D3D Usage [%]"), "gput": wa("GPU Temperature [°C]"),
        "edclim": wa("CPU EDC Limit [%]"),
        "hold": pct_near_max(clk_avg[idx[0]:idx[-1]+1]),
    }
    print(f"===== {tag} — rule '{rule}' =====")
    print(f"  sampel {len(win)} | durasi ~{dur:.0f} s | {batt_str} (level {chglvl:.0f}%)")
    print(f"  clock avg {r['clk']:.0f} MHz (max {r['clkmax']:.0f}) | effective {r['eff']:.0f} | limit global {r['lim']:.0f}")
    print(f"  boost hold >=95% max: {r['hold']:.0f}% sampel")
    print(f"  package {r['pkg']:.1f} W (max {r['pkgmax']:.1f}) | core {r['corep']:.1f} W")
    print(f"  temp {r['temp']:.1f}/{r['tmax']:.0f} °C | vcore {r['vcore']:.3f} V | EDC {r['edc']:.0f} A ({r['edclim']:.0f}% limit) | TDC {r['tdc']:.0f} A")
    print(f"  throttle power {100*r['thr']:.0f}% | thermal {100*r['thrth']:.0f}% | GPU util {r['gpu']:.0f}% {r['gput']:.0f}°C")
    cm = sorted(core_max, key=lambda x: -x[1])
    print("  per-core clock max:", ", ".join(f"C{i}:{v:.0f}" for i, v in cm))
    print(f"  perf/W: {SCORE[tag]/r['pkg']:.0f} pts/W | skor/GHz: {SCORE[tag]/(r['clk']/1000):.0f}")
    print()