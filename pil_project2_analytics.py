"""
Pacific International Lines Canada -- HS Classification & Duty Optimization Analytics
Chart Type: C -- HS Classification & Duty
Seed: 1191 | Run: 32 | Application #: 336
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1191)
chapters = ["Ch.87","Ch.84","Ch.85","Ch.39","Ch.73","Ch.76","Ch.28","Ch.48"]
base_vols = [3100, 2100, 1450, 800, 700, 380, 260, 140]
noise = rng.integers(-50, 50, 8)
volumes = [max(50, b + n) for b, n in zip(base_vols, noise)]
total = sum(volumes)
mfn_rates = [6.5, 2.5, 5.5, 6.5, 3.5, 6.5, 6.5, 6.0]
cusma_rates = [0.0] * 8

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in (ax1, ax2): ax.set_facecolor("white")

colors_bar = [TEAL, NAVY, AMBER, RED, SLATE, "#26A69A", "#78909C", "#EF6C00"]
ax1.bar(chapters, volumes, color=colors_bar, alpha=0.88, width=0.65)
ax1.set_title(f"HS Chapter Import Volume -- Pacific International Lines Canada\nTotal: {total:,} units", fontsize=9.2, color=NAVY, fontweight="bold")
ax1.set_xlabel("HS Chapter", fontsize=8); ax1.set_ylabel("Import Units", fontsize=8)
ax1.tick_params(axis='x', labelsize=7); ax1.tick_params(axis='y', labelsize=7)
for i, v in enumerate(volumes):
    ax1.text(i, v + 28, str(v), ha='center', fontsize=6.5, color=NAVY)

x = np.arange(len(chapters)); width = 0.35
ax2.bar(x - width/2, mfn_rates, width, label="MFN Rate (%)", color=RED, alpha=0.8)
ax2.bar(x + width/2, cusma_rates, width, label="CUSMA Rate (%)", color=TEAL, alpha=0.8)
ax2.set_title("MFN vs CUSMA Duty Rates by Chapter", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("HS Chapter", fontsize=8); ax2.set_ylabel("Duty Rate (%)", fontsize=8)
ax2.set_xticks(x); ax2.set_xticklabels(chapters, fontsize=7)
ax2.legend(fontsize=7)

fig.tight_layout(pad=1.5)
fig.savefig("chart_p2.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print(f"chart_p2.png saved | Total units: {total:,} | Volumes: {volumes}")
