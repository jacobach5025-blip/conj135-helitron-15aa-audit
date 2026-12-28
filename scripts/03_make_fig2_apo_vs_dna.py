#!/usr/bin/env python3
# 업데이트: 2026-12-28 17:55 KST
"""03_make_fig2_apo_vs_dna.py — Figure 2 for the #135 audit.

apo vs native dsDNA vs G/C-exchanged dsDNA across 3 conditions x 5 models = 15 AF3 models:
  (A) protein Cα pLDDT per model (apo 64.7–65.4 → native 72.4–74.5 / G/C-exchanged 74.1–75.3)
  (B) within-protein (A–A) PAE median per model (19.6–21.4 Å → 6.9–7.2 / 6.9–7.3 Å)
  (C) pTM per model (0.25–0.27 → 0.31–0.32)
  (D) chain-pair ipTM: A–B (protein–top strand), A–C (protein–bottom strand), B–C (duplex strands)
  (E) PAE A→B and A→C median per model (native vs G/C-exchanged — fully overlapping)
  (F) DNA pLDDT per model (both strands, ~50–52)

Reads results/verified_numbers.json; writes figures/fig2_apo_vs_dna_15models.{png,pdf} at 300 dpi.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(os.path.join(RES, "verified_numbers.json")))
MODELS = D["models"]
RM = D["ranges_means"]
DV = D["delta_vs_apo"]

CONDS = ["native", "gcex", "apo"]
COL = {"native": "#1F5F8B", "gcex": "#C8A45C", "apo": "#8A97A8"}
LAB = {"native": "native dsDNA", "gcex": "G/C-exchanged dsDNA", "apo": "apo (no DNA)"}


def vals(cond, key):
    return [r[key] for r in MODELS if r["condition"] == cond]


def rng(cond, key, fmt="{:.2f}"):
    r = RM[cond]["ranges"].get(key)
    if not r:
        return "—"
    return f"{fmt.format(r[0])}–{fmt.format(r[1])}"


fig = plt.figure(figsize=(13.4, 8.6))
gs = fig.add_gridspec(2, 3, hspace=0.42, wspace=0.30, left=0.06, right=0.985, top=0.90, bottom=0.10)

# ---- helper: 3-condition strip plot
def strip_panel(ax, key, title, ylabel, fmt="{:.2f}", note=None, ylim=None, note_loc="top"):
    for i, cond in enumerate(CONDS):
        v = vals(cond, key)
        if any(x is None for x in v):
            ax.text(i, 0.5, "n/a\n(no DNA)", ha="center", va="center", fontsize=7, color="#8A97A8",
                    transform=ax.get_xaxis_transform())
            continue
        xs = i + np.linspace(-0.13, 0.13, len(v))
        ax.scatter(xs, v, s=34, color=COL[cond], edgecolor="white", linewidth=0.6, zorder=3,
                   label=LAB[cond] if key == "plddt_protein_CA" else None)
        m = float(np.mean(v))
        ax.plot([i - 0.24, i + 0.24], [m, m], color=COL[cond], lw=1.4, zorder=2)
        ytxt = max(v) + (0.045 * (ylim[1] - ylim[0]) if ylim else 0.055 * (max(v) - min(v) + 1e-9))
        ax.text(i, ytxt, rng(cond, key, fmt), ha="center", va="bottom", fontsize=6.2, color=COL[cond], fontweight="bold")
    ax.set_xticks(range(3))
    ax.set_xticklabels(["native\n+DNA", "G/C-exch.\n+DNA", "apo\n(no DNA)"], fontsize=6.9)
    ax.set_ylabel(ylabel, fontsize=7.8)
    ax.set_title(title, loc="left", fontsize=8.8, fontweight="bold")
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if ylim:
        ax.set_ylim(*ylim)
    if note:
        if note_loc == "bottom":
            ax.text(0.015, 0.035, note, transform=ax.transAxes, fontsize=5.7, color="#33465C", va="bottom",
                    bbox=dict(boxstyle="round,pad=0.28", fc="#F4F7FA", ec="#CBD3DD", lw=0.5))
        else:
            ax.text(0.015, 0.975, note, transform=ax.transAxes, fontsize=5.7, color="#33465C", va="top",
                    bbox=dict(boxstyle="round,pad=0.28", fc="#F4F7FA", ec="#CBD3DD", lw=0.5))


# (A) pLDDT CA
axA = fig.add_subplot(gs[0, 0])
strip_panel(axA, "plddt_protein_CA", "A  Protein Cα pLDDT (all 75 residues)",
            "mean Cα pLDDT", ylim=(61.0, 78.0),
            note=f"Δ vs apo (mean): native {DV['plddt_protein_CA']['native']:+.2f} · "
                 f"G/C-exch. {DV['plddt_protein_CA']['gcex']:+.2f}\n"
                 f"native vs G/C-exch.: ranges overlap, no separation", note_loc="bottom")

# (B) AA PAE median
axB = fig.add_subplot(gs[0, 1])
strip_panel(axB, "pae_median_AA", "B  Within-protein PAE median (75 × 75 tokens)",
            "median PAE (Å)", fmt="{:.1f}", ylim=(0.0, 25.0),
            note=f"Δ vs apo (mean): native {DV['pae_median_AA']['native']:+.2f} Å · "
                 f"G/C-exch. {DV['pae_median_AA']['gcex']:+.2f} Å\n"
                 f"DNA-induced folding in 5/5 models of BOTH DNA conditions")

# (C) pTM
axC = fig.add_subplot(gs[0, 2])
strip_panel(axC, "ptm", "C  pTM (15 models)", "pTM", fmt="{:.2f}", ylim=(0.22, 0.37),
            note=f"Δ vs apo (mean): native {DV['ptm']['native']:+.3f} · G/C-exch. {DV['ptm']['gcex']:+.3f}")

# (D) chain-pair ipTM (A–B, A–C, B–C)
axD = fig.add_subplot(gs[1, 0])
metrics = [("pair_iptm_A_B", "A–B (protein–top)", "#1F5F8B"),
           ("pair_iptm_A_C", "A–C (protein–bottom)", "#5B8DB8"),
           ("pair_iptm_B_C", "B–C (DNA strands)", "#2B6654")]
x = np.arange(2)
w = 0.24
for j, (key, lab, col) in enumerate(metrics):
    for i, cond in enumerate(["native", "gcex"]):
        v = vals(cond, key)
        xs = i + (j - 1) * w + np.linspace(-0.05, 0.05, len(v))
        axD.scatter(xs, v, s=26, color=col, edgecolor="white", linewidth=0.5, zorder=3,
                    label=lab if i == 0 else None)
        axD.plot([i + (j - 1) * w - 0.07, i + (j - 1) * w + 0.07], [np.mean(v)] * 2, color=col, lw=1.2)
    axD.text(1.12, np.mean(vals("gcex", key)), f"{rng('native', key)} / {rng('gcex', key)}", fontsize=5.6,
             color=col, va="center")
axD.set_xticks(x)
axD.set_xticklabels(["native dsDNA", "G/C-exchanged dsDNA"], fontsize=6.9)
axD.set_xlim(-0.45, 1.95)
axD.set_ylabel("chain-pair ipTM", fontsize=7.8)
axD.set_ylim(0.0, 0.45)
axD.set_title("D  Chain-pair ipTM — DNA binding not separated (0.06–0.08)", loc="left",
              fontsize=8.4, fontweight="bold")
axD.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axD.spines[s].set_visible(False)
axD.legend(fontsize=5.6, frameon=False, loc="upper left", ncol=1)

# (E) PAE A->B / A->C median per model
axE = fig.add_subplot(gs[1, 1])
for i, cond in enumerate(["native", "gcex"]):
    for j, (key, ls, mk) in enumerate([("pae_median_A_to_B", "-", "o"), ("pae_median_A_to_C", "--", "s")]):
        v = vals(cond, key)
        ms = list(range(5))
        axE.plot(np.array(ms) + (i - 0.5) * 0.12, v, ls, marker=mk, ms=3.4, lw=1.0, color=COL[cond],
                 alpha=1.0 if j == 0 else 0.55,
                 label=f"{LAB[cond]} A→{'B' if j == 0 else 'C'} ({rng(cond, key):s})")
axE.set_xticks(range(5))
axE.set_xticklabels([f"m{i}" for i in range(5)], fontsize=6.8)
axE.set_xlabel("model (one seed per condition)", fontsize=7.2)
axE.set_ylabel("PAE median A→strand (Å)", fontsize=7.8)
axE.set_title("E  Protein→DNA PAE median — native vs G/C-exch. overlap", loc="left",
              fontsize=8.4, fontweight="bold")
axE.set_ylim(25.0, 29.2)
axE.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axE.spines[s].set_visible(False)
axE.legend(fontsize=5.2, frameon=False, loc="lower right", ncol=1)

# (F) DNA pLDDT
axF = fig.add_subplot(gs[1, 2])
strip_panel(axF, "plddt_dna_all", "F  DNA all-atom pLDDT (both strands, 80 nt)", "mean pLDDT", fmt="{:.1f}",
            ylim=(44, 58), note="duplex intact in 10/10 DNA models:\n40/40 Watson–Crick base pairs (B–C PAE min 1.5–1.8 Å)")

fig.suptitle("Claude Conjecture #135 — AF3 3 conditions × 5 models = 15 models (all template-free): "
             "DNA-induced folding, but no native-vs-G/C-exchanged separation",
             fontsize=10.8, fontweight="bold", y=0.965)
fig.text(0.5, 0.032,
         "All 15 models: templates/ absent, _ma_template = 0, chain A = 75-aa FamA_1 array (verified from mmCIF CA sequence). "
         "DNA jobs: B = 40-nt top strand, C = 40-nt bottom strand (verified from mmCIF P sequence); 155 tokens; apo 75 tokens. "
         "Numbers: results/verified_numbers.json (recomputed by scripts/01_analyze_af3_15models.py).",
         ha="center", va="center", fontsize=5.8, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig2_apo_vs_dna_15models")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
