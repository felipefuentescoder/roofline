import matplotlib.pyplot as plt
import numpy as np

# --- 1. Hardware Constants ---
PEAK_OPS = 16.0        # Ops/Cycle
PEAK_BW = 12.8         # Bytes/Cycle
RIDGE = PEAK_OPS / PEAK_BW  # 1.25 Ops/Byte

# --- 2. Plot Setup ---
fig, ax = plt.subplots(figsize=(10, 6))
# Generate X-axis data (Operational Intensity)
x = np.logspace(-1, 2, 500)
# Calculate the Roofline (Min of Bandwidth Slope and Peak Compute)
y_roof = np.minimum(PEAK_BW * x, PEAK_OPS)

# Draw the Main Roofline
ax.plot(x, y_roof, color='black', linewidth=2.5, label='Hardware Limit')
ax.fill_between(x, 0.01, y_roof, color='gray', alpha=0.1)

# --- 3. ANNOTATIONS ---

# A. Ridge Point (Coordinate Only)
ax.plot(RIDGE, PEAK_OPS, 'o', color='#d62728', markersize=10, zorder=10)
ax.text(RIDGE, PEAK_OPS * 1.3, 
        f"Ridge Point\n({RIDGE:.2f}, {PEAK_OPS:.1f})", 
        color='#d62728', fontweight='bold', ha='center', fontsize=11)

# B. Peak Performance (Horizontal)
# Placed to the far right above the flat line
ax.text(40, PEAK_OPS * 1.1, 
        f"Peak Performance\n{PEAK_OPS} Ops/cycle", 
        color='black', fontweight='bold', ha='right', fontsize=10)

# C. Bandwidth (Slope)
# Placed on the early part of the diagonal
# Rotation aligns text with the visual slope (approx 30-35 deg usually works for log-log)
ax.text(0.15, (0.15 * PEAK_BW) * 1.4, 
        f"Bandwidth: {PEAK_BW} B/cycle", 
        color='black', fontweight='bold', rotation=32, fontsize=10)


# --- 4. (Optional) Kernel Context ---
kernel_lines = {"AXPY": 0.33, "Dot Prod": 0.5, "GEMV": 1.0}
colors = ['#e74c3c', '#e67e22', '#f1c40f']

for (name, ai), color in zip(kernel_lines.items(), colors):
    y_intersect = min(PEAK_BW * ai, PEAK_OPS)
    ax.vlines(ai, 0.01, y_intersect, color=color, linestyle='--', alpha=0.5)
    ax.text(ai, 0.02, name, color=color, rotation=90, ha='center', fontweight='bold')

# --- 5. Formatting ---
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlim(0.1, 60)
ax.set_ylim(0.1, PEAK_OPS * 4) # Extra headroom for labels

ax.set_xlabel('Operational Intensity (Ops/Byte)', fontweight='bold')
ax.set_ylabel('Performance (Ops/Cycle)', fontweight='bold')
ax.set_title('Roofline Analysis: FXP16 Architecture', pad=15)

ax.grid(True, which="both", ls="-", alpha=0.2)

plt.tight_layout()
plt.show()

