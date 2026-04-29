"""
Pacific International Lines Canada -- Trade Compliance & Documentation Analytics
Chart Type: D -- Trade Compliance & Documentation
Seed: 1190 | Run: 32 | Application #: 336
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1190)
months = np.arange(1, 25)
base_c = 92.6; base_e = 5.9
compliance = base_c + rng.normal(0, 0.38, 24)
errors = base_e + rng.normal(0, 0.28, 24)
errors -= np.arange(24) * 0.024
compliance = np.clip(compliance, 90.5, 94.8)
errors = np.clip(errors, 3.8, 8.0)

xlabels = [f"M{i}" for i in range(1, 25)]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in (ax1, ax2): ax.set_facecolor("white")

ax1.plot(months, compliance, color=TEAL, linewidth=2, marker='s', markersize=3)
ax1.axhline(base_c, color=SLATE, linestyle='--', linewidth=1, label=f"Base {base_c}%")
ax1.set_title("Trade Compliance Rate -- Pacific International Lines Canada", fontsize=9.5, color=NAVY, fontweight="bold")
ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Compliance Rate (%)", fontsize=8)
ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
ax1.legend(fontsize=7)
peak_c_idx = int(np.argmax(compliance))
ax1.annotate(f"M{peak_c_idx+1}: {compliance[peak_c_idx]:.2f}%",
    xy=(peak_c_idx+1, compliance[peak_c_idx]), xytext=(peak_c_idx+1-4, compliance[peak_c_idx]+0.22),
    fontsize=7, color=AMBER)

ax2.bar(months, errors, color=RED, alpha=0.75, width=0.7)
ax2.axhline(base_e, color=SLATE, linestyle='--', linewidth=1, label=f"Base {base_e}%")
ax2.set_title("Documentation Error Rate -- Declining Trend", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("Error Rate (%)", fontsize=8)
ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7)
ax2.legend(fontsize=7)
trough_e_idx = int(np.argmin(errors))
ax2.annotate(f"M{trough_e_idx+1}: {errors[trough_e_idx]:.2f}%",
    xy=(trough_e_idx+1, errors[trough_e_idx]), xytext=(trough_e_idx+1-4, errors[trough_e_idx]+0.32),
    fontsize=7, color=AMBER)

fig.tight_layout(pad=1.5)
fig.savefig("chart_p1.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print(f"chart_p1.png saved | Peak compliance M{peak_c_idx+1}={compliance[peak_c_idx]:.2f}% | Trough error M{trough_e_idx+1}={errors[trough_e_idx]:.2f}%")
