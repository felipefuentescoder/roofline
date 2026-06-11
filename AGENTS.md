# Rooflines — RISC-V roofline analysis plots

## Scripts

- `roof.py`–`roof4.py` — standalone Python scripts generating roofline plots
- `roof.html` — interactive roofline tool using Chart.js (CDN, no bundler)

## Running

```bash
python3 roof.py    # requires matplotlib + numpy
```

**Gotcha:** scripts call `plt.show()` (interactive display). On a headless machine, prepend:
```python
import matplotlib
matplotlib.use('Agg')
```
or use `MPLBACKEND=Agg python3 roof.py`.

Deps: `pip install matplotlib numpy` (not tracked in a requirements file).

`roof.html` needs no build — open directly in a browser.

## Conventions

- `.gitignore` ignores `*~` and `tmp`.
- `Figure_1.png` is a stale render artifact; treat as ephemeral.
- No tests, no linting, no typechecking.

## Context

This repo lives at `/usr/local/tools/riscv/stests/rooflines` — one of several test suites under `stests`. It is self-contained with no cross-package dependencies.
