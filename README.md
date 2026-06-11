# Roofline Analysis for RISC-V

Roofline plots visualizing the relationship between operational intensity (Ops/Byte) and performance (Ops/Cycle) for a 16-bit fixed-point RISC-V architecture.

## Scripts

| Script | What it shows |
|--------|--------------|
| `roof.py` | Basic roofline with kernel intensity markers (AXPY, Dot, GEMV) |
| `roof2.py` | Ridge point highlighted with drop-lines and annotated coordinates |
| `roof3.py` | Annotated peak compute, bandwidth slope, and ridge point |
| `roof4.py` | Kernel constraint points with (x,y) coordinates and connecting arrows |
| `roof.html` | Interactive version — adjust peak Ops, bandwidth, and GEMM block size live |

## Usage

```bash
# Install dependencies
pip install matplotlib numpy

# Run any script
python3 roof.py
python3 roof2.py
python3 roof3.py
python3 roof4.py

# Interactive version (open in browser)
open roof.html
```

On a headless machine, set the matplotlib backend before running:

```bash
MPLBACKEND=Agg python3 roof.py
```

## Hardware Model

All scripts model a fixed-point 16-bit accelerator with:

| Parameter | Value |
|-----------|-------|
| Peak Ops  | 16 Ops/Cycle |
| Peak BW   | 12.8 Bytes/Cycle |
| Ridge     | 1.25 Ops/Byte |

## Project Structure

```
roof.html     — interactive Chart.js roofline tool
roof.py       — basic roofline plot
roof2.py      — ridge-point highlight
roof3.py      — annotated peak/bw/ridge
roof4.py      — kernel constraint arrows
```

Generated plot: `Figure_1.png` (stale artifact, delete/recreate as needed).
