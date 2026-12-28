#!/usr/bin/env python3
# 업데이트: 2026-12-28 17:55 KST
"""04_make_fig3_clash_ranking_pos4_slip.py — Figure 3 for the #135 audit.

(A) has_clash = 0.0 flag (15/15) vs recomputed protein–DNA heavy-atom overlaps <2.0 Å (10/10 DNA models;
    143 pairs, 53 pairs <1.5 Å, minimum 0.38 Å) with the minimum distance per model.
(B) ranking_score inversion: apo model m0 (0.45) outranks every DNA complex model (native max 0.40,
    G/C-exchanged max 0.37).
(C) pos4 (His/Asn) contact-slip map: for each of the 10 DNA models x 5 pos4 residues (4 N, 19 H, 34 N,
    49 H, 64 H) the nearest DNA base (sidechain–base distance), shown in top-strand coordinates with the
    contacted base; the canonical target (residue 4 ↔ top 29, 19 ↔ 25, 34 ↔ 21, 49 ↔ 17, 64 ↔ 13) is shown
    above; background colour = array polarity relative to the top strand (blue = antiparallel, orange =
    parallel); gold frame = canonical 3rd-base contact (<4 Å).

Reads results/verified_numbers.json; writes figures/fig3_clash_ranking_pos4_slip.{png,pdf} at 300 dpi.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(os.path.join(RES, "verified_numbers.json")))
MODELS = D["models"]
CL = D["clash_analysis"]
RT = D["ranking_score_inversion"]
SLIP = D["pos4_contact_slip"]

DNA_MODELS = [r for r in MODELS if r["condition"] in ("native", "gcex")]
COL = {"native": "#1F5F8B", "gcex": "#C8A45C", "apo": "#8A97A8"}
C_NAVY = "#1B2A41"

fig = plt.figure(figsize=(13.6, 10.0))
gs = fig.add_gridspec(2, 2, height_ratios=[0.95, 1.45], hspace=0.30, wspace=0.22,
                      left=0.055, right=0.985, top=0.905, bottom=0.06)

# ------------------------------------------------------------------ (A) clash contradiction
axA = fig.add_subplot(gs[0, 0])
xs = np.arange(len(DNA_MODELS))
lt2 = [r["contacts_lt2"] for r in DNA_MODELS]
mind = [r["min_prot_dna_dist"] for r in DNA_MODELS]
cols = [COL[r["condition"]] for r in DNA_MODELS]
axA.bar(xs, lt2, color=cols, alpha=0.85, width=0.68, label="recomputed pairs < 2.0 Å (count)")
for x, v in zip(xs, lt2):
    axA.text(x, v + 1.4, str(v), ha="center", va="bottom", fontsize=6.2, color=C_NAVY, fontweight="bold")
axA.set_ylabel("protein–DNA heavy-atom pairs < 2.0 Å", fontsize=7.8)
axA.set_xticks(xs)
axA.set_xticklabels([f'{r["short"]}{r["model"]}' for r in DNA_MODELS], fontsize=6.8)
axA.set_ylim(0, 96)
axA.set_xlabel("DNA models  (N = native, G = G/C-exchanged)", fontsize=7.2)
axA.axhline(0, color=C_NAVY, lw=0.8)
axA2 = axA.twinx()
axA2.plot(xs, mind, "o-", color="#8E4139", lw=1.3, ms=4.5, label="minimum heavy-atom distance (Å)")
axA2.axhline(2.0, color="#8E4139", lw=0.9, ls="--", alpha=0.8)
axA2.set_ylabel("minimum heavy-atom distance (Å)", fontsize=7.6, color="#8E4139")
axA2.set_ylim(0.0, 3.8)
axA2.text(9.45, 2.05, "2.0 Å", fontsize=5.8, color="#8E4139", ha="right", va="bottom")
for s in ("top",):
    axA.spines[s].set_visible(False)
    axA2.spines[s].set_visible(False)
axA.set_title("A  has_clash = 0.0 (15/15) vs recomputed <2.0 Å overlaps (10/10 DNA models)", loc="left",
              fontsize=8.9, fontweight="bold")
axA.text(0.015, 0.975,
         f"has_clash = 0.0 in all 15/15 models\n"
         f"overlaps <2.0 Å: 10/10 DNA models · 143 pairs (native 121, G/C-exch. 22)\n"
         f"<1.5 Å: 53 pairs · minimum 0.38 Å (N3: 56 CG–C15 DT)\n"
         f"per model: native 2–54 pairs · G/C-exchanged 2–10 pairs",
         transform=axA.transAxes, fontsize=5.8, color="#33465C", va="top",
         bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))
h1, l1 = axA.get_legend_handles_labels()
h2, l2 = axA2.get_legend_handles_labels()
axA.legend(h1 + h2, l1 + l2, fontsize=5.6, frameon=False, loc="upper right", bbox_to_anchor=(1.0, 1.0))

# ------------------------------------------------------------------ (B) ranking_score inversion
axB = fig.add_subplot(gs[0, 1])
for cond, mk in [("apo", "D"), ("native", "o"), ("gcex", "s")]:
    v = [r["ranking_score"] for r in MODELS if r["condition"] == cond]
    axB.plot(range(5), v, "-", marker=mk, ms=5.0, lw=1.4, color=COL[cond],
             label=f'{cond} (max {max(v):.2f})' if cond != "gcex" else f'G/C-exchanged (max {max(v):.2f})')
axB.scatter([0], [RT["apo_m0_ranking_score"]], s=150, facecolor="none", edgecolor="#8E4139", lw=1.8, zorder=5)
axB.annotate(f'apo m0 = {RT["apo_m0_ranking_score"]:.2f}\n> native max 0.40\n> G/C-exch. max 0.37',
             xy=(0.05, RT["apo_m0_ranking_score"]), xytext=(0.55, 0.425), fontsize=6.2, color="#8E4139",
             fontweight="bold",
             arrowprops=dict(arrowstyle="->", color="#8E4139", lw=1.0))
axB.set_xticks(range(5))
axB.set_xticklabels([f"m{i}" for i in range(5)], fontsize=6.8)
axB.set_xlabel("model index within condition (one seed per condition)", fontsize=7.2)
axB.set_ylabel("AF3 ranking_score", fontsize=7.8)
axB.set_ylim(0.22, 0.50)
axB.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axB.spines[s].set_visible(False)
axB.set_title("B  ranking_score inversion — apex belongs to the DNA-free (apo) model", loc="left",
              fontsize=8.9, fontweight="bold")
axB.legend(fontsize=5.9, frameon=False, loc="lower left")

# ------------------------------------------------------------------ (C) contact-slip map
axC = fig.add_subplot(gs[1, :])
res_labels = ["N4", "H19", "N34", "H49", "H64"]
canon_pos = SLIP["canonical_top_positions"]
native_tb = SLIP["canonical_expected_top_bases_native"]
gcex_tb = SLIP["canonical_expected_top_bases_gcex"]
code_exp = SLIP["code_expected"]

nrow = len(DNA_MODELS)
axC.set_xlim(-1.55, 5.20)
axC.set_ylim(-3.05, nrow + 2.05)

# legend band at the top
axC.add_patch(Rectangle((0.02, nrow + 1.42), 0.16, 0.32, facecolor="#E4EDF5", edgecolor="#CBD3DD", lw=0.6))
axC.text(0.24, nrow + 1.58, "array antiparallel to top strand (slope < 0)", va="center", fontsize=6.0, color=C_NAVY)
axC.add_patch(Rectangle((2.42, nrow + 1.42), 0.16, 0.32, facecolor="#F8ECDF", edgecolor="#CBD3DD", lw=0.6))
axC.text(2.64, nrow + 1.58, "array parallel to top strand (slope > 0)", va="center", fontsize=6.0, color=C_NAVY)
axC.add_patch(Rectangle((3.95, nrow + 1.42), 0.16, 0.32, facecolor="none", edgecolor="#B8860B", lw=2.2))
axC.text(4.16, nrow + 1.58, "★ canonical 3rd-base contact (<4 Å)", va="center", fontsize=5.8, color="#8A6A2C",
         fontweight="bold")

# top reference: canonical register
axC.text(-1.45, nrow + 0.72, "canonical code register", ha="left", va="center", fontsize=6.8, color=C_NAVY,
         fontweight="bold")
axC.text(-1.45, nrow + 0.42, "(last unit ↔ first repeat)", ha="left", va="center", fontsize=5.4, color="#54657A")
for j in range(5):
    axC.add_patch(Rectangle((j, nrow + 0.30), 1, 0.50, facecolor="#EDE3CC", edgecolor="#C8A45C", lw=0.8))
    axC.text(j + 0.5, nrow + 0.64, f"{res_labels[j]} → top {canon_pos[j]}", ha="center", va="center",
             fontsize=6.8, color=C_NAVY, fontweight="bold")
    axC.text(j + 0.5, nrow + 0.43, f"code {code_exp[j]} · native top {native_tb[j]} · G/C-exch. top {gcex_tb[j]}",
             ha="center", va="center", fontsize=5.1, color="#6B5A2E")

for i, r in enumerate(DNA_MODELS):
    y = nrow - 1 - i
    pm = SLIP["per_model"][f'{r["condition"]}_m{r["model"]}']
    pol = pm["polarity"]
    bg = "#E4EDF5" if pol == "antiparallel_to_top_strand" else "#F8ECDF"
    axC.text(-0.10, y + 0.56, f'{r["condition"]} m{r["model"]}', ha="right", va="center", fontsize=7.4,
             fontweight="bold", color=COL[r["condition"]])
    axC.text(-0.10, y + 0.26, f'slope {pm["slope"]:+.1f} · {"antiparallel" if pol == "antiparallel_to_top_strand" else "parallel"}',
             ha="right", va="center", fontsize=5.5, color="#54657A")
    for j, q in enumerate(pm["nearest"]):
        axC.add_patch(Rectangle((j, y + 0.05), 1.0, 0.90, facecolor=bg, edgecolor="#CBD3DD", lw=0.6))
        canon_hit = (q["top_pos"] == canon_pos[j])
        if canon_hit:
            axC.add_patch(Rectangle((j, y + 0.05), 1.0, 0.90, facecolor="none", edgecolor="#B8860B", lw=2.4))
        axC.text(j + 0.5, y + 0.62, f'{q["top_pos"]}{q["contacted_base"]}', ha="center", va="center",
                 fontsize=10.5 if q["dist"] < 4.0 else 8.5, fontweight="bold",
                 color=(C_NAVY if q["dist"] < 4.0 else "#9AA6B2"))
        axC.text(j + 0.5, y + 0.28, f'{q["dist"]:.1f} Å · top {q["top_base"]}', ha="center", va="center",
                 fontsize=5.0, color="#54657A")
        if canon_hit:
            axC.text(j + 0.92, y + 0.80, "★", ha="right", va="center", fontsize=7, color="#B8860B")

axC.set_xticks([j + 0.5 for j in range(5)])
axC.set_xticklabels([f"{res_labels[j]}\n(unit {j+1}, pos4)" for j in range(5)], fontsize=7.2)
axC.set_yticks([])
axC.set_title("C  pos4 (His/Asn) contact-slip map — nearest DNA base per residue and model "
              "(canonical register never reproduced: 0/10 models)", loc="left", fontsize=8.9, fontweight="bold")
for sp in ("top", "right", "left", "bottom"):
    axC.spines[sp].set_visible(False)

tot = SLIP["totals"]
axC.text(-1.45, -0.62,
         f"totals: canonical 3rd-base contact (any atom <4 Å) {tot['n_canonical_contact']}/50 residue–model pairs · "
         f"code match on the top-strand base {tot['n_code_match_top_strand']}/50 (native m2 N4 → top 29 C) · "
         f"code match on the contacted base {tot['n_code_match_contacted_base']}/50 (native m2 N4; G/C-exch. m4 N34 via bottom-strand C)",
         fontsize=5.10, color="#33465C", va="center", ha="left")
axC.text(-1.45, -1.05,
         f"polarity: {tot['n_models_parallel_to_top_strand']} models parallel / {tot['n_models_antiparallel_to_top_strand']} antiparallel to the top strand "
         f"(native 4 antiparallel + 1 parallel; G/C-exchanged 1 antiparallel + 4 parallel) — register slips 0–20 nt and flips polarity across models; "
         f"no base-specific discrimination between native and G/C-exchanged DNA.",
         fontsize=5.10, color="#33465C", va="center", ha="left")
axC.text(-1.45, -1.48,
         "Canonical alignment by the code (last unit ↔ first repeat): U5(H64) ↔ R1 top13 · U4(H49) ↔ R2 top17 · U3(N34) ↔ R3 top21 · "
         "U2(H19) ↔ R4 top25 · U1(N4) ↔ R5 top29. Gold frame ★ marks the only two canonical contacts "
         "(native m2 N4 at 2.92 Å; G/C-exch. m4 N34 at 3.82 Å).",
         fontsize=5.10, color="#555555", va="center", ha="left")
axC.text(-1.45, -1.92,
         "All 10 DNA models: one seed per condition (native 135001, G/C-exchanged 135002); models are pseudo-replicates. "
         "Residues 4, 19, 34, 49, 64 are the fourth position of units 1–5 (N, H, N, H, H); the protein is identical in both conditions.",
         fontsize=5.10, color="#555555", va="center", ha="left")
axC.text(-1.45, -2.38,
         "cell = nearest DNA base (top-strand position + contacted base) · sidechain–base distance (Å) · top-strand base at that position. "
         "Row label: fitted slope of nearest-base top position vs unit index (nt per unit) and polarity.",
         fontsize=5.10, color="#555555", va="center", ha="left")

fig.suptitle("Claude Conjecture #135 — AF3 15-model audit: clash-flag contradiction, ranking_score inversion, "
             "and the pos4 contact-slip map", fontsize=10.8, fontweight="bold", y=0.965)
fig.text(0.5, 0.018,
         "All numbers recomputed from local AF3 outputs by scripts/01_analyze_af3_15models.py → results/verified_numbers.json "
         "(clash_analysis, ranking_score_inversion, pos4_contact_slip). AF3 output is subject to the AlphaFold Server Output "
         "Terms of Use; no coordinates are redistributed.", ha="center", va="center", fontsize=5.8, color="#555555")

out = os.path.join(FIG, "fig3_clash_ranking_pos4_slip")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
