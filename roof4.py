import matplotlib.pyplot as plt
import numpy as np

# --- 1. Hardware Constants ---
PEAK_OPS = 16.0        # Ops/Cycle
PEAK_BW = 12.8         # Bytes/Cycle
RIDGE = PEAK_OPS / PEAK_BW  # 1.25 Ops/Byte

# --- 2. Kernel Data (Memory Bound) ---
# Name: Arithmetic Intensity (Ops/Byte)
kernels = {
    "AXPY": 0.333,
    "Dot Prod": 0.5,
    "GEMV": 1.0
}

# --- 3. Plot Setup ---
fig, ax = plt.subplots(figsize=(12, 7)) # Slightly larger for text
x = np.logspace(-1, 2, 500)
y_roof = np.minimum(PEAK_BW * x, PEAK_OPS)

# Draw Roof
ax.plot(x, y_roof, color='black', linewidth=2.5, label='Hardware Limit')
ax.fill_between(x, 0.01, y_roof, color='gray', alpha=0.1)

# --- 4. ANNOTATIONS ---

# A. Ridge Point (The Hardware Limit)
ax.plot(RIDGE, PEAK_OPS, 'D', color='#d62728', markersize=8, zorder=10)
ax.annotate(f"Ridge Point\n({RIDGE:.2f}, {PEAK_OPS:.1f})", 
            xy=(RIDGE, PEAK_OPS), 
            xytext=(RIDGE * 1.0, PEAK_OPS * 1.2), # Offset to right
            arrowprops=dict(arrowstyle="-", color='#d62728'),
            color='#d62728', fontweight='bold', fontsize=10)

# B. Kernel Max Performance Points (The Software Limits)
colors = ['#e74c3c', '#e67e22', '#f1c40f']

for (name, ai), color in zip(kernels.items(), colors):
    # Calculate Max Performance (Memory Bound = AI * BW)
    max_perf = ai * PEAK_BW
    
    # Plot the point on the slope
    ax.plot(ai, max_perf, 'o', color=color, markersize=8, zorder=10)
    
    # Drop-line for visual clarity
    ax.vlines(ai, 0, max_perf, color=color, linestyle=':', alpha=0.6)
    
    # Annotation with (x,y)
    # We adjust text position based on the point to avoid overlap
    ax.annotate(f"{name}\n({ai:.2f}, {max_perf:.1f})", 
                xy=(ai, max_perf),
                xytext=(ai * 0.6, max_perf * 1.4), # Offset to top-left
                arrowprops=dict(arrowstyle="->", color=color, connectionstyle="arc3,rad=0.2"),
                color=color, fontweight='bold', fontsize=9, ha='center')

# C. Global Labels
ax.text(10, PEAK_OPS * 1.1, f"Peak Compute: {PEAK_OPS} Ops/cyc", 
        color='black', fontweight='bold', ha='right')
ax.text(0.12, (0.12 * PEAK_BW) * 1.3, f"Bandwidth: {PEAK_BW} B/cyc", 
        color='black', fontweight='bold', rotation=42)

# --- 5. Formatting ---
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlim(0.1, 20)
ax.set_ylim(1, PEAK_OPS * 2)

ax.set_xlabel('Operational Intensity (Ops/Byte)', fontweight='bold')
ax.set_ylabel('Performance (Ops/Cycle)', fontweight='bold')
ax.set_title(f'Roofline: Kernel Constraints (Ridge @ {RIDGE:.2f})', pad=15)

ax.grid(True, which="both", ls="-", alpha=0.15)
plt.tight_layout()
plt.show()

