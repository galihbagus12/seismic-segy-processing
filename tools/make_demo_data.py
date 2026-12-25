"""Buat file SEGY demo kecil untuk repo GitHub.

Jalankan: python tools/make_demo_data.py
Tidak menimpa file asli.
"""
from pathlib import Path
import numpy as np
import segyio

OUT = Path(__file__).resolve().parent.parent


def make(path, ntraces, nsamples, seed):
    if path.exists():
        return path
    rng = np.random.default_rng(seed)
    t = np.arange(nsamples, dtype=np.float32)
    data = np.empty((ntraces, nsamples), dtype=np.float32)
    for i in range(ntraces):
        delay = 30 + (i % 12) * 3
        wavelet = np.exp(-((t - delay) / 6.0) ** 2) * np.sin(2 * np.pi * (t - delay) / 18.0)
        data[i] = wavelet * (0.6 + 0.4 * rng.random()) + 0.02 * rng.standard_normal(nsamples)

    spec = segyio.spec()
    spec.format = 5
    spec.sorting = 2
    spec.samples = list(range(nsamples))
    spec.ilines = [1]
    spec.xlines = list(range(1, ntraces + 1))
    spec.offsets = [0]

    with segyio.create(path, spec) as f:
        f.text[0] = "DEMO SEGY - generated for GitHub portfolio. Not real field data.".ljust(3200).encode("ascii")
        for i in range(ntraces):
            f.header[i] = {
                segyio.TraceField.INLINE_3D: 1,
                segyio.TraceField.CROSSLINE_3D: i + 1,
                segyio.TraceField.TRACE_SEQUENCE_LINE: i + 1,
                segyio.TraceField.TRACE_SAMPLE_INTERVAL: 2000,
            }
            f.trace[i] = data[i]
    return path


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, nt, ns, seed in [("demo_gather.sgy", 24, 500, 42), ("demo_line.sgy", 60, 600, 7)]:
        p = make(OUT / name, nt, ns, seed)
        print(f"{p.name}: {p.stat().st_size/1024:.0f} KB")
