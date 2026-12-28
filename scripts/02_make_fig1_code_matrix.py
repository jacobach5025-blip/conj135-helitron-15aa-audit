#!/usr/bin/env python3
# 업데이트: 2026-12-28 17:55 KST
"""02_make_fig1_code_matrix.py — Figure 1 for the #135 audit.

(A) 5-family / 7-locus 33/33 H->G / N->C code matrix (E. disa GCA_964271725.1), re-derived from the
    packaged Phase-1 snapshot (last unit aligned to first repeat).
(B) 5' flank + 4-bp repeat array + 3' flank of each locus with the third base of every repeat highlighted.
(C) Phase-1 genome funnel (330,957 ORFs -> 81 PF14214 hits -> 14 array-bearing ORFs -> 7 loci / 5 families
    -> 33/33 matched) and the consensus-absence result (VKKYQQKH verbatim 0 hits; relaxed 6-frame hits
    35 / 31, none scoring >= 9/15).
(D) Verification summary: prior audits 0 (scoped public indexes), template circularity 0, STPR caveat,
    B. piniaria partial match.

Reads results/verified_numbers.json; writes figures/fig1_code_matrix_33of33.{png,pdf} at 300 dpi.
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
P1 = D["phase1"]
FAMS = P1["families"]

C_N = "#1F5F8B"   # Asn
C_H = "#B05A3C"   # His
C_G = "#2B6654"   # G
C_C = "#C8A45C"   # C
C_MATCH = "#E8F1EC"
C_NAVY = "#1B2A41"
C_SLATE = "#54657A"
C_GOLD = "#C8A45C"

fig = plt.figure(figsize=(13.6, 9.2))
gs = fig.add_gridspec(2, 2, width_ratios=[1.62, 1.0], height_ratios=[1.0, 1.0],
                      hspace=0.30, wspace=0.14, left=0.045, right=0.985, top=0.895, bottom=0.06)

# ------------------------------------------------------------------ (A) code matrix
axA = fig.add_subplot(gs[0, 0])
nrow, ncol = len(FAMS), 5
axA.set_xlim(-1.75, ncol + 2.55)
axA.set_ylim(0, nrow + 1.25)
for i in range(nrow):
    y = nrow - 1 - i
    f = FAMS[i]
    # row label
    axA.text(-0.08, y + 0.62, f["id"], ha="right", va="center", fontsize=7.6, fontweight="bold", color=C_NAVY)
    axA.text(-0.08, y + 0.28, f'{f["chrom"].split(".")[0]} {f["strand"]}  {f["orf_len_aa"]} aa',
             ha="right", va="center", fontsize=5.3, color=C_SLATE)
    for k in range(ncol):
        x = k + 0.04
        if k < f["n_repeats"]:
            c = f["cells"][k]
            col_pos4 = C_N if c["pos4"] == "N" else C_H
            col_base = C_G if c["observed_3rd_base"] == "G" else C_C
            axA.add_patch(Rectangle((x, y + 0.06), 0.92, 0.88, facecolor=C_MATCH if c["match"] else "#F6E3DF",
                                    edgecolor="#CBD3DD", lw=0.6))
            axA.text(x + 0.06, y + 0.72, f'{c["pos4"]}{c["unit_index_from_nterm"]}', ha="left", va="center",
                     fontsize=6.2, color=col_pos4, fontweight="bold")
            axA.text(x + 0.46, y + 0.70, "→", ha="center", va="center", fontsize=8.5, color="#7A8794")
            axA.text(x + 0.80, y + 0.70, c["predicted_3rd_base"], ha="center", va="center", fontsize=12.5,
                     fontweight="bold", color=col_base)
            axA.text(x + 0.46, y + 0.30, f'rep{k+1}: {c["observed_3rd_base"]}', ha="center", va="center",
                     fontsize=5.5, color="#33465C")
            axA.text(x + 0.80, y + 0.30, "✓" if c["match"] else "✗", ha="center", va="center", fontsize=8.5,
                     color="#2B6654" if c["match"] else "#8E4139", fontweight="bold")
        else:
            axA.add_patch(Rectangle((x, y + 0.06), 0.92, 0.88, facecolor="#F4F7FA", edgecolor="#E1E6EC", lw=0.5))
            axA.text(x + 0.46, y + 0.50, "—", ha="center", va="center", fontsize=8, color="#AAB4BF")
    axA.text(ncol + 0.16, y + 0.52, f'{f["predicted_3rd_5to3"]}  =  {f["observed_3rd_5to3"]}   ({f["match"]})',
             ha="left", va="center", fontsize=8.0, color=C_NAVY, fontweight="bold")

# column headers (repeat 1..5 = 5'->3' top-strand positions 13,17,21,25,29)
for k in range(ncol):
    axA.text(k + 0.50, nrow + 0.56, f"repeat {k+1}", ha="center", va="center", fontsize=7.4, fontweight="bold",
             color=C_NAVY)
    axA.text(k + 0.50, nrow + 0.24, f"3rd base @ top {13 + 4 * k}", ha="center", va="center", fontsize=5.6,
             color=C_SLATE)
axA.text(-0.08, nrow + 0.56, "locus", ha="right", va="center", fontsize=7.2, color=C_SLATE)
axA.text(-0.08, nrow + 0.24, "last unit ↔ first repeat", ha="right", va="center", fontsize=5.6, color=C_SLATE)
axA.text(ncol + 0.16, nrow + 0.56, "predicted = observed", ha="left", va="center", fontsize=7.4, fontweight="bold",
         color=C_NAVY)
axA.text(ncol + 0.16, nrow + 0.24, "(5′→3′ third bases)", ha="left", va="center", fontsize=5.6, color=C_SLATE)
axA.text(ncol + 0.16, -0.42, f'TOTAL  {P1["matched_positions"]}/{P1["total_units"]} = '
         f'{100 * P1["match_rate"]:.0f}%  ·  {P1["total_loci"]} loci / 5 families', ha="left", va="center",
         fontsize=8.4, color="#2B6654", fontweight="bold")
axA.set_title("A  33/33 H→G / N→C code matrix — Erebia disa GCA_964271725.1 (re-derived from Phase-1 snapshot)",
              loc="left", fontsize=9.4, fontweight="bold")
axA.axis("off")

# ------------------------------------------------------------------ (B) repeat arrays with 3rd bases highlighted
axB = fig.add_subplot(gs[1, 0])
axB.set_xlim(0, 1)
axB.set_ylim(0, nrow + 0.6)
for i in range(nrow):
    y = nrow - 1 - i
    f = FAMS[i]
    axB.text(0.0, y + 0.5, f["id"], ha="left", va="center", fontsize=6.6, fontweight="bold", color=C_NAVY)
    x0 = 0.075
    # upstream flank, repeat array, downstream flank as monospaced characters
    seq = f"{f['flank_up_10']} {f['array']} {f['flank_down_10']}"
    for j, ch in enumerate(seq):
        xx = x0 + j * 0.0132
        if j < 10:
            col, wt = "#9AA6B2", "normal"
        elif j == 10:
            col, wt = "#9AA6B2", "normal"
        elif j < 31:
            k = (j - 11) // 4
            pos = (j - 11) % 4
            if pos == 2:
                col, wt = (C_G if ch == "G" else C_C), "bold"
                axB.add_patch(Rectangle((xx - 0.0016, y + 0.30), 0.0112, 0.42,
                                        facecolor="#E8F1EC", edgecolor="#CBD3DD", lw=0.4))
            else:
                col, wt = "#54657A", "normal"
        else:
            col, wt = "#9AA6B2", "normal"
        axB.text(xx, y + 0.51, ch, ha="left", va="center", fontsize=6.2, family="DejaVu Sans Mono",
                 color=col, fontweight=wt)
    axB.text(0.985, y + 0.51, f'3rd: {f["observed_3rd_5to3"]}', ha="right", va="center", fontsize=6.6,
             color=C_NAVY, fontweight="bold", family="DejaVu Sans Mono")
axB.text(0.075 + 5 * 0.0132, nrow + 0.25, "5′ flank (10 nt)", ha="center", va="center", fontsize=5.8, color=C_SLATE)
axB.text(0.075 + 10.5 * 0.0132 + 20 * 0.0066, nrow + 0.25, "20-nt 4-bp repeat array (5′→3′)", ha="center",
         va="center", fontsize=5.8, color=C_SLATE)
axB.text(0.075 + 31.5 * 0.0132 + 10 * 0.0066, nrow + 0.25, "3′ flank", ha="center", va="center", fontsize=5.8,
         color=C_SLATE)
axB.set_title("B  Repeat arrays with the third base of every 4-bp repeat highlighted (green G / gold C)",
              loc="left", fontsize=9.4, fontweight="bold")
axB.axis("off")

# ------------------------------------------------------------------ (C) genome funnel
axC = fig.add_subplot(gs[0, 1])
steps = [
    ("6-frame ORFs ≥100 aa", 330957),
    ("PF14214 Helitron_like_N hits", 81),
    ("array-bearing ORFs (15-aa ×4–5)", 14),
    ("loci with matched 5′ 4-bp array", 7),
    ("matched unit ↔ repeat positions", 33),
]
ypos = np.arange(len(steps))[::-1]
vals = [s[1] for s in steps]
colors = ["#8A97A8", "#54657A", "#1F5F8B", "#2B6654", "#C8A45C"]
# log-scale horizontal bars
axC.barh(ypos, [np.log10(max(v, 1)) for v in vals], color=colors, height=0.62)
for y, (lab, v) in zip(ypos, steps):
    axC.text(np.log10(max(v, 1)) + 0.08, y, f"{v:,}", va="center", ha="left", fontsize=8.2, fontweight="bold",
             color=C_NAVY)
axC.set_yticks(ypos)
axC.set_yticklabels([s[0] for s in steps], fontsize=6.6)
axC.set_xlim(0, 7.0)
axC.set_ylim(-2.35, 4.65)
axC.set_xticks([])
for s in ("top", "right", "bottom", "left"):
    axC.spines[s].set_visible(False)
axC.set_yticks([])
axC.set_title("C  Phase-1 genome scan funnel (E. disa, log scale)", loc="left", fontsize=9.4, fontweight="bold")
axC.text(-0.15, -0.85,
         "5 families / 7 loci: FamA_1, FamA_2 (identical array), FamC, FamB_1, FamB_2, FamG, FamF — 33/33 (100%).\n"
         "Consensus VKKYQQKH verbatim 0 hits (codon-degenerate regex 0;\n"
         "relaxed 6-frame: E. disa 35 / B. piniaria 31 hits, none ≥9/15).",
         fontsize=5.4, color="#33465C", va="top", ha="left",
         bbox=dict(boxstyle="round,pad=0.30", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

# ------------------------------------------------------------------ (D) verification summary
axD = fig.add_subplot(gs[1, 1])
axD.axis("off")
pa = P1["prior_audit"]
tc = P1["template_circularity"]
lines = [
    ("PRIOR INDEPENDENT AUDITS — 0 (scoped indexes, 2026-12-28 16:20–16:45 KST)", C_NAVY, 6.4, "bold"),
    ("DataCite 6 queries 0 (sweep 97: #135/Helitron 0) · Zenodo 0", "#33465C", 5.1, "normal"),
    ("GitHub 0 (127 claude-conjecture repos + 9 genome-gazing repos; issues 0;", "#33465C", 5.1, "normal"),
    ("code search 401 unauthenticated) · Europe PMC 0 · Crossref 0 (background only)", "#33465C", 5.1, "normal"),
    ("OpenAlex q1 0; q2–q4 HTTP 429 (recorded only) · Web search 0 audit hits", "#33465C", 5.1, "normal"),
    ("", C_NAVY, 3.4, "normal"),
    ("TEMPLATE CIRCULARITY — NONE", C_NAVY, 6.4, "bold"),
    ("E. disa UniProt entries: 0 → no AFDB model for these sequences", "#33465C", 5.1, "normal"),
    ("PDB 'Helitron transposase': only 7LCC (bat Helraiser + LTS, cryo-EM 3.66 Å;", "#33465C", 5.1, "normal"),
    ("modeled 110–1495; N-terminal 1–109 unresolved)", "#33465C", 5.1, "normal"),
    ("STPR/FMBP-1 precedents 5D23 (1.95 Å), 5D2Q, 5D2S: 23-aa repeats read 4 bp mainly", "#8A6A2C", 5.1, "normal"),
    ("by SHAPE — no homology to 15-aa units. AF3 useStructureTemplate=false:", "#8A6A2C", 5.1, "normal"),
    ("0 templates/ dirs; 0 _ma_template rows in 15/15 mmCIF", "#8A6A2C", 5.1, "normal"),
    ("", C_NAVY, 3.4, "normal"),
    ("B. piniaria (GCA_977969895.1) — PARTIAL / unconfirmed", C_NAVY, 6.4, "bold"),
    ("45 PF14214 hits → 18 array-bearing ORFs; units close to printed consensus", "#33465C", 5.1, "normal"),
    ("(PEVHRESVKKYTSSK, PQVNRDAVKKYRSNK …); repeat matching partial (7/10),", "#33465C", 5.1, "normal"),
    ("flagged unconfirmed — not counted in 33/33", "#33465C", 5.1, "normal"),
    ("", C_NAVY, 3.4, "normal"),
    ("AF3 DESIGN — 3 of 6 inputs executed; 3 NOT EXECUTED (reversed, unit-swap, H↔N)", C_NAVY, 6.4, "bold"),
    ("protein 75 aa (FamA_1) + dsDNA 40 bp (top 40 nt + revcomp bottom) → 155 tokens;", "#33465C", 5.1, "normal"),
    ("apo 75 tokens; seeds 135001 / 135002 / 135006 (executed), 135003–135005 (not run)", "#33465C", 5.1, "normal"),
]
y = 1.0
for txt, col, fs, wt in lines:
    if txt == "":
        y -= 0.026
        continue
    axD.text(0.0, y, txt, transform=axD.transAxes, fontsize=fs, color=col, fontweight=wt, va="top", ha="left")
    y -= 0.050 if fs > 6.0 else 0.040
axD.set_title("D  Verification — prior work, template circularity, design", loc="left",
              fontsize=9.0, fontweight="bold")

fig.suptitle("Claude Conjecture #135 — Phase-1 code matrix: 5 E. disa Helitron families, 7 loci, 33/33 (100%) H→G / N→C matches",
             fontsize=11.0, fontweight="bold", y=0.965)
fig.text(0.5, 0.020,
         "Rule (Phase 1): last 15-aa unit aligned to first 4-bp repeat; His → G, Asn → C (Asn with Thr at unit position 7 → G). "
         "FamA_1 is the AF3 representative (residues 4, 19, 34, 49, 64 = N, H, N, H, H). "
         "Sources: results/verified_numbers.json → phase1; data/phase1/GCA_964271725.1_representative_families.json.",
         ha="center", va="center", fontsize=5.9, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig1_code_matrix_33of33")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
