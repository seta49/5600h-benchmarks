"""LINPACK-style benchmark di laptop (Windows).

Cara kerjanya sama kayak LINPACK asli: selesaikan sistem persamaan linear
padat Ax = b pakai LU decomposition (di sini via numpy.linalg.solve yang
memanggil LAPACK dgesv — penerus langsung rutin LINPACK).

Skor dihitung dalam GFLOPS: 2/3 * N^3 / waktu (jumlah FLOP LU decomposition
dengan partial pivoting untuk matriks N x N).
"""

import platform
import time

import numpy as np


def bench(n: int, trials: int = 3) -> tuple[float, float]:
    """Jalankan benchmark untuk ukuran matriks N. Return (waktu terbaik, GFLOPS)."""
    rng = np.random.default_rng(42)  # seed tetap biar hasil reproducible
    best = float("inf")
    for i in range(trials):
        A = rng.standard_normal((n, n))
        b = rng.standard_normal(n)

        t0 = time.perf_counter()
        x = np.linalg.solve(A, b)  # LAPACK dgesv = LU + partial pivoting
        dt = time.perf_counter() - t0

        # Verifikasi: residual relatif ||Ax - b|| / ||b|| harus kecil (~1e-10)
        resid = float(np.linalg.norm(A @ x - b) / np.linalg.norm(b))
        print(f"    trial {i+1}: {dt:.3f}s   residual={resid:.2e}")
        best = min(best, dt)

    gflops = (2.0 / 3.0 * n**3) / best / 1e9
    return best, gflops


def main() -> None:
    print("=" * 62)
    print("LINPACK-STYLE BENCHMARK  (numpy / LAPACK dgesv)")
    print("=" * 62)
    print(f"Python : {platform.python_version()}")
    print(f"numpy  : {np.__version__}")
    try:
        np.show_runtime()  # info BLAS/LAPACK yang dipakai
    except Exception:
        pass
    try:
        import os
        print(f"OpenBLAS threads: {os.environ.get('OPENBLAS_NUM_THREADS', 'auto (semua core)')}")
    except Exception:
        pass
    print("-" * 62)

    # Ukuran matriks mirip LINPACK klasik (100/1000/10000) + intermediate
    sizes = [1000, 2000, 4000, 8000]
    results = []
    for n in sizes:
        print(f"N={n:>5}  (memori matriks ~{n*n*8/1e6:.0f} MB)")
        dt, gflops = bench(n)
        results.append((n, dt, gflops))
        print(f"    -> {dt:.3f}s  =  {gflops:8.1f} GFLOPS\n")

    print("=" * 62)
    print("RINGKASAN")
    print(f"{'N':>6} {'waktu (s)':>10} {'GFLOPS':>10}")
    for n, dt, g in results:
        print(f"{n:>6} {dt:>10.3f} {g:>10.1f}")
    print("=" * 62)
    print("Catatan: 1 GFLOPS = 1 miliar operasi floating-point per detik.")
    print("Angka ini performa single-socket riil (bukan peak teoritis vendor).")


if __name__ == "__main__":
    main()
