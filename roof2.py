import matplotlib.pyplot as plt
import numpy as np

# --- 1. Hardware Constants ---
PEAK_OPS = 16.0        # Ops/Cycle
PEAK_BW = 12.8         # Bytes/Cycle
RIDGE = PEAK_OPS / PEAK_BW  # 1.25 Ops/Byte

# --- 2. Kernel Intensities ---
# AXPY: 0.33, Dot: 0.5, GEMV: 1.0
kernel_lines = {
    "AXPY": 2/6,
    "Dot Prod": 2/4,
    "GEMV": 2/2
}

# --- 3. Plot Setup ---
fig, ax = plt.subplots(figsize=(10, 6))
x = np.logspace(-1, 2, 500)
y_roof = np.minimum(PEAK_BW * x, PEAK_OPS)

# Draw Base Roofline
ax.plot(x, y_roof, color='black', linewidth=2, label='Hardware Limit')
ax.fill_between(x, 0.01, y_roof, color='gray', alpha=0.1)

# --- 4. HIGHLIGHT THE RIDGE POINT ---
# A. Marker at the inflection point
ax.plot(RIDGE, PEAK_OPS, 'D', color='#d62728', markersize=10, zorder=10, label='Ridge Point')

# B. Drop-lines to axes to show exact coordinates
ax.vlines(RIDGE, 0, PEAK_OPS, color='#d62728', linestyle=':', linewidth=1.5)
ax.hlines(PEAK_OPS, 0, RIDGE, color='#d62728', linestyle=':', linewidth=1.5)

# C. Annotation
ax.annotate(
    f'Ridge Point\n{RIDGE:.2f} Ops/Byte', 
    xy=(RIDGE, PEAK_OPS), 
    xytext=(RIDGE * 2.5, PEAK_OPS * 0.6),
    arrowprops=dict(facecolor='black', shrink=0.05, width=1.5),
    fontsize=11, fontweight='bold', color='#d62728'
)

# --- 5. Add Kernel Context (Faded) ---
colors = ['#e74c3c', '#e67e22', '#f1c40f'] 
for (name, ai), color in zip(kernel_lines.items(), colors):
    y_intersect = min(PEAK_BW * ai, PEAK_OPS)
    ax.vlines(ai, 0, y_intersect, color=color, linestyle='--', alpha=0.6)
    ax.text(ai, y_intersect * 1.3, name, color=color, rotation=90, ha='center', fontsize=9)

# Formatting
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlim(0.1, 50)
ax.set_ylim(0.1, PEAK_OPS * 2.5)

ax.set_xlabel('Operational Intensity (Ops/Byte)', fontweight='bold')
ax.set_ylabel('Performance (Ops/Cycle)', fontweight='bold')
ax.set_title(f'Roofline Analysis: Ridge Point @ {RIDGE:.2f} Ops/Byte', pad=15)

ax.legend(loc='lower right')
ax.grid(True, which="both", ls="-", alpha=0.2)

plt.tight_layout()
plt.show()

