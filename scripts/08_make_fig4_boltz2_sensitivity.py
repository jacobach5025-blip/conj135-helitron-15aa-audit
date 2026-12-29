#!/usr/bin/env python3
# 업데이트: 2026-12-29 10:00 KST
"""08_make_fig4_boltz2_sensitivity.py — Figure 4 (v1.2.0): Cross-engine sensitivity analysis.

Reads results/boltz2_sensitivity_v1_2_0.json (recomputed from data/boltz2/ raw outputs) and writes
figures/fig_boltz2_sensitivity.{png,pdf} at 300 dpi.

Panels
  A  strand-averaged pair-ipTM per model — AF3 (native / G/C-exchanged) vs Boltz-2 Scientific (5 vs 5);
     nested threshold counts ≥0.75 / ≥0.80 / ≥0.82 annotated (3-dp tabulated values).
  B  mean PAE over the two A-row blocks (pae[A→B], pae[A→C]; DNA scored when aligned on protein A) per model.
  C  PAE minima — two definitions reported separately for Boltz-2 (strand-wise minima averaged; block-global min)
     with the AF3 equivalents (grouped bars = median; dots = individual models).
  D  <2.0 Å protein–DNA heavy-atom contacts — AF3 (10/10 models, 143 pairs, min 0.38 Å) vs Boltz-2 (0/10, 0 pairs,
     min 2.40–2.44 Å); caveat: Boltz-2 ran with use_potentials=True (AF3 did not).
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

for f in ["NotoSansKR-Regular.ttf", "NotoSansKR-Bold.ttf", "NotoSansKR-Medium.ttf"]:
    fp = os.path.join(FONT_DIR, f)
    if os.path.isfile(fp):
        font_manager.fontManager.addfont(fp)
plt.rcParams["font.family"] = "Noto Sans KR"
plt.rcParams["axes.unicode_minus"] = False

J = json.load(open(os.path.join(RES, "boltz2_sensitivity_v1_2_0.json")))
M = J["models"]
S = J["summary"]
CE = J["cross_engine"]
TH = J["threshold_counts"]

C = {"af3_n": "#7A8FA6", "af3_g": "#B9A67C", "b2_n": "#1F5F8B", "b2_g": "#C8A45C"}
LBL = ["AF3\nnative", "AF3\nG/C-exch.", "Boltz-2\nnative", "Boltz-2\nG/C-exch."]


def b2vals(cond, key):
    return [m[key] for m in M if m["condition"] == cond]


def af3vals(cond, key):
    return [r[key] for r in CE["af3"][cond]["per_model"]]


def strip4(ax, series, cols, fmt="{:.2f}", ylim=None, med_label=True, label_x=0.30):
    for i, v in enumerate(series):
        xs = i + np.linspace(-0.13, 0.13, len(v))
        ax.scatter(xs, v, s=38, color=cols[i], edgecolor="white", linewidth=0.7, zorder=3)
        med = float(np.median(v))
        ax.plot([i - 0.26, i + 0.26], [med] * 2, color=cols[i], lw=1.8, zorder=4, solid_capstyle="butt")
        if med_label:
            ax.text(i + label_x, med, fmt.format(med), ha="left", va="center", fontsize=6.4,
                    color=cols[i], fontweight="bold", zorder=5,
                    bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.75))
    ax.set_xticks(range(4))
    ax.set_xticklabels(LBL, fontsize=7.0)
    ax.set_xlim(-0.45, 3.45)
    if ylim:
        ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig = plt.figure(figsize=(13.8, 9.0))
gs = fig.add_gridspec(2, 2, hspace=0.40, wspace=0.26, left=0.075, right=0.985, top=0.895, bottom=0.115)

# ---------------- Panel A: strand-averaged pair-ipTM
axA = fig.add_subplot(gs[0, 0])
series = [af3vals("native", "strand_avg_pair_iptm"), af3vals("gcex", "strand_avg_pair_iptm"),
          b2vals("native", "strand_avg_pair_iptm"), b2vals("gcex", "strand_avg_pair_iptm")]
cols = [C["af3_n"], C["af3_g"], C["b2_n"], C["b2_g"]]
strip4(axA, series, cols, fmt="{:.3f}", ylim=(0.0, 1.0))
for t, ls in [(0.75, ":"), (0.80, "--"), (0.82, "-.")]:
    axA.axhline(t, color="#8E4139", lw=0.7, ls=ls, alpha=0.75, zorder=1)
    axA.text(-0.43, t + 0.008, f"≥{t:.2f}", ha="left", va="bottom", fontsize=5.5, color="#8E4139",
             bbox=dict(boxstyle="round,pad=0.10", fc="white", ec="none", alpha=0.8))
th = TH["rounded_3dp_as_tabulated"]
axA.text(0.012, 0.975,
         "Boltz-2 중첩 임계값 분포 (모델별 두 가닥 평균 ipTM, 3자리 표기값 기준)\n"
         f"  ≥0.75: native {th['ge_0.75']['native_n']}/5 vs G/C {th['ge_0.75']['gcex_n']}/5\n"
         f"  ≥0.80: native {th['ge_0.80']['native_n']}/5 vs G/C {th['ge_0.80']['gcex_n']}/5\n"
         f"  ≥0.82: native {th['ge_0.82']['native_n']}/5 vs G/C {th['ge_0.82']['gcex_n']}/5 (역전)\n"
         "(unrounded 0.81986 → ≥0.82: 1/5 vs 1/5, 동률)",
         transform=axA.transAxes, fontsize=5.7, color="#33465C", va="top",
         bbox=dict(boxstyle="round,pad=0.3", fc="#F4F7FA", ec="#CBD3DD", lw=0.5))
axA.set_ylabel("strand-averaged pair-ipTM", fontsize=8.2)
axA.set_title("A  Pair-ipTM — AF3 vs Boltz-2 (strand-averaged, per model)", loc="left", fontsize=9.2,
              fontweight="bold")

# ---------------- Panel B: mean PAE (A-row blocks)
axB = fig.add_subplot(gs[0, 1])
series = [af3vals("native", "mean_pae_A_rows"), af3vals("gcex", "mean_pae_A_rows"),
          b2vals("native", "mean_pae_A_rows"), b2vals("gcex", "mean_pae_A_rows")]
strip4(axB, series, cols, fmt="{:.2f} Å", ylim=(0.0, 30.0))
axB.set_ylabel("mean PAE, A-row blocks pae[A→B], pae[A→C] (Å)", fontsize=8.2)
axB.set_title("B  Mean PAE — DNA scored when aligned on protein A (per model)", loc="left", fontsize=9.2,
              fontweight="bold")
axB.text(0.012, 0.035,
         "낮을수록 인터페이스 신뢰도 높음 · 같은 정의로 두 엔진 재계산\n"
         "Boltz-2: native 14.29 → G/C 7.38 Å (중앙값)\n"
         "AF3: native 25.37 → G/C 25.94 Å",
         transform=axB.transAxes, fontsize=5.8, color="#33465C", va="bottom",
         bbox=dict(boxstyle="round,pad=0.3", fc="#F4F7FA", ec="#CBD3DD", lw=0.5))
axB.legend(handles=[
    plt.Line2D([], [], marker="o", ls="none", color=C["af3_n"], ms=5, label="AF3 native"),
    plt.Line2D([], [], marker="o", ls="none", color=C["af3_g"], ms=5, label="AF3 G/C-exchanged"),
    plt.Line2D([], [], marker="o", ls="none", color=C["b2_n"], ms=5, label="Boltz-2 native"),
    plt.Line2D([], [], marker="o", ls="none", color=C["b2_g"], ms=5, label="Boltz-2 G/C-exchanged"),
], fontsize=5.8, frameon=False, loc="upper right", ncol=1, handletextpad=0.3)

# ---------------- Panel C: PAE minima — two definitions (Boltz-2, with AF3 equivalents)
axC = fig.add_subplot(gs[1, 0])
gcols = [C["af3_n"], C["af3_g"], C["b2_n"], C["b2_g"]]
m1 = [af3vals("native", "pae_min_strand_avg"), af3vals("gcex", "pae_min_strand_avg"),
      b2vals("native", "pae_min_strand_avg"), b2vals("gcex", "pae_min_strand_avg")]
m2 = [af3vals("native", "pae_min_block_global"), af3vals("gcex", "pae_min_block_global"),
      b2vals("native", "pae_min_block_global"), b2vals("gcex", "pae_min_block_global")]
for i in range(4):
    for j, (vals, off, hatch) in enumerate([(m1[i], -0.19, None), (m2[i], 0.19, "///")]):
        med = float(np.median(vals))
        axC.bar(i + off, med, width=0.32, color=gcols[i], alpha=0.85 if j == 0 else 0.55,
                edgecolor="white", linewidth=0.4, zorder=2, hatch=hatch)
        xs = i + off + np.linspace(-0.10, 0.10, len(vals))
        axC.scatter(xs, vals, s=26, color=gcols[i], edgecolor="white", linewidth=0.5, zorder=4)
        axC.text(i + off, med + 0.35, f"{med:.2f}", ha="center", va="bottom", fontsize=5.8,
                 color=gcols[i], fontweight="bold", zorder=5)
axC.set_xticks(range(4))
axC.set_xticklabels(LBL, fontsize=7.0)
axC.set_xlim(-0.45, 3.45)
axC.set_ylim(0, 19.5)
axC.set_ylabel("PAE minimum (Å)", fontsize=8.2)
axC.set_title("C  PAE min — 두 정의 분리 표기 (막대 = 중앙값, 점 = 모델)", loc="left",
              fontsize=8.9, fontweight="bold")
axC.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axC.spines[s].set_visible(False)
axC.legend(handles=[
    plt.Rectangle((0, 0), 1, 1, fc="#6B7A8C", alpha=0.85, ec="white", label="① 가닥별 최솟값 산술평균"),
    plt.Rectangle((0, 0), 1, 1, fc="#6B7A8C", alpha=0.55, ec="white", hatch="///", label="② 두 블록(A→B ∪ A→C) 전역 최솟값"),
], fontsize=6.0, frameon=False, loc="upper right", ncol=1)

# ---------------- Panel D: <2.0 Å heavy-atom contacts
axD = fig.add_subplot(gs[1, 1])
af3_cl = CE["af3_clash_pooled"]
b2_cl = CE["boltz2_clash_pooled"]
af3_n = CE["af3"]["native"]
af3_g = CE["af3"]["gcex"]
b2_n = CE["boltz2"]["native"]
b2_g = CE["boltz2"]["gcex"]
xpos = np.arange(4)
models_hit = [af3_n["n_models_min_lt2"], af3_g["n_models_min_lt2"], b2_n["n_models_min_lt2"], b2_g["n_models_min_lt2"]]
pairs = [af3_n["sub2_pairs_total"], af3_g["sub2_pairs_total"], b2_n["sub2_pairs_total"], b2_g["sub2_pairs_total"]]
axD.bar(xpos, models_hit, width=0.56, color=[C["af3_n"], C["af3_g"], C["b2_n"], C["b2_g"]],
        edgecolor="white", zorder=3)
for i, (h, p) in enumerate(zip(models_hit, pairs)):
    axD.text(i, h + 0.12, f"{h}/5 모델\n{p}쌍", ha="center", va="bottom", fontsize=6.6,
             color="#33465C", fontweight="bold")
axD.set_xticks(xpos)
axD.set_xticklabels(LBL, fontsize=7.0)
axD.set_ylim(0, 7.0)
axD.set_yticks([0, 1, 2, 3, 4, 5])
axD.set_ylabel("<2.0 Å 접촉이 있는 모델 수 (n / 5)", fontsize=8.2)
axD.set_title("D  단백질–DNA 중원자 <2.0 Å 접촉 — AF3 10/10·143쌍 vs Boltz-2 0/10·0쌍", loc="left",
              fontsize=8.8, fontweight="bold")
axD.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axD.spines[s].set_visible(False)
axD.text(0.012, 0.975,
         f"최소 거리 min d:  AF3 {af3_cl['min_dist'][0]:.2f}–{af3_cl['min_dist'][1]:.2f} Å  ·  "
         f"Boltz-2 {b2_cl['min_dist'][0]:.2f}–{b2_cl['min_dist'][1]:.2f} Å\n"
         "⚠ Boltz-2는 use_potentials=True (추론 개입) · AF3는 아님\n"
         "→ 순수 정확도 비교로 해석 금지",
         transform=axD.transAxes, fontsize=6.0, color="#8E4139", va="top",
         bbox=dict(boxstyle="round,pad=0.3", fc="#FBF3EE", ec="#D9B7A5", lw=0.6))

fig.suptitle("Claude Conjecture #135 — Cross-engine sensitivity analysis: Boltz-2 Scientific 5 vs 5 against the AF3 15-model audit "
             "(탐색적 기술통계 · 추론적 p값 없음)",
             fontsize=11.0, fontweight="bold", y=0.965)
fig.text(0.5, 0.040,
         "Boltz-2 (boltz-community 2.10.12; Colab Tesla T4): Boltz-2 Scientific preset — diffusion_samples=5, recycling_steps=5, "
         "use_potentials=True, step_scale=1.638 (default 1.5), max_msa_seqs=8192, --use_msa_server → query-only MSA (1 unique sequence), no seed. "
         "m0–m4 = confidence-ranked models (not paired replicates); no inferential p-values.\n"
         "Direction (verified, Boltz-community v2.10.12 compute_ptms / compute_pae_summaries): pair_chains_iptm[0][1] = rows B × cols A "
         "(protein A scored in the DNA-B frame) → strand-averaged pair-ipTM = mean of [0][1] and [0][2]; mean PAE = pae rows A × cols B/C "
         "(DNA scored when aligned on protein A). Recalculated from data/boltz2/ by scripts/analyze_boltz2_sensitivity.py → "
         "results/boltz2_sensitivity_v1_2_0.json.",
         ha="center", va="center", fontsize=5.6, color="#555555", linespacing=1.35)

out = os.path.join(FIG, "fig_boltz2_sensitivity")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
