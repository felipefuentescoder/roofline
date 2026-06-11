import matplotlib.pyplot as plt
import numpy as np

# --- 1. Hardware Constants ---
PEAK_OPS = 16.0        # Ops/Cycle
PEAK_BW = 12.8         # Bytes/Cycle
RIDGE = PEAK_OPS / PEAK_BW  # 1.25 Ops/Byte

# --- 2. Kernel Intensities (For 2-Byte Elements) ---
# Derived from: Ops / (Bytes_Read + Bytes_Written)
# AXPY: 2 ops / 6 bytes = 0.33
# Dot:  2 ops / 4 bytes = 0.5
# GEMV: 2N^2 ops / 2N^2 bytes (approx) = 1.0
kernel_lines = {
    "AXPY (0.33)": 2 / 6,
    "Dot Prod (0.5)": 2 / 4,
    "GEMV (1.0)": 2 / 2
}

# --- 3. Plot Setup ---
fig, ax = plt.subplots(figsize=(10, 6))
x = np.logspace(-1, 2, 500)
y_roof = np.minimum(PEAK_BW * x, PEAK_OPS)

# Draw Roof
ax.plot(x, y_roof, color='k', linewidth=2, label='Hardware Limit')
ax.fill_between(x, 0.01, y_roof, color='gray', alpha=0.1)

# --- 4. Add Vertical Kernel Lines ---
colors = ['#e74c3c', '#e67e22', '#f1c40f'] # Red, Orange, Yellow
for (name, ai), color in zip(kernel_lines.items(), colors):
    # Draw the vertical line
    ax.axvline(x=ai, color=color, linestyle='--', linewidth=1.5)

    # Calculate intersection with roof for label placement
    y_intersect = min(PEAK_BW * ai, PEAK_OPS)

    # Add Label
    ax.text(ai, y_intersect * 1.2, name, color=color,
            fontweight='bold', rotation=90, ha='center', va='bottom')

    # Add a "Dot" at the intersection
    ax.plot(ai, y_intersect, 'o', color=color, zorder=3)

# --- 5. Add GEMM / Inversion Region ---
# These scale with N, so they sit far to the right (Compute Bound)
ax.axvspan(RIDGE * 2, 100, color='#2ecc71', alpha=0.1)
ax.text(10, PEAK_OPS / 2, "GEMM / Matrix Inv\n(Compute Bound)",
        color='#27ae60', fontweight='bold', ha='center')

# Formatting
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlim(0.1, 50)
ax.set_ylim(0.1, PEAK_OPS * 2)
ax.set_xlabel('Arithmetic Intensity (Ops / Byte)')
ax.set_ylabel('Performance (Ops / Cycle)')
ax.set_title(f'Roofline: Fixed Point 16-bit (Ridge: {RIDGE:.2f} Ops/Byte)')

ax.grid(True, which="both", ls="--", alpha=0.3)
plt.tight_layout()
plt.show()
