#!/usr/bin/env python3
# 업데이트: 2026-12-28 22:00 KST
"""05_write_manuscript_md.py — writes the English manuscript MANUSCRIPT.md for the #135 audit.

Every number is formatted from results/verified_numbers.json (recomputed by
scripts/01_analyze_af3_15models.py). v1.1.0 adds the 2026-12-28 independent
statistical audit (results/independent_audit_v1_1_0.json) and the peer-review
Major Revision terminology/statistics corrections. Output: MANUSCRIPT.md.
"""
import os
import json

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
D = json.load(open(os.path.join(PKG, "results", "verified_numbers.json")))
AUD = json.load(open(os.path.join(PKG, "results", "independent_audit_v1_1_0.json")))
UPDATE_TS = os.environ.get("CONJ135_UPDATE_TS", "2026-12-28 22:00 KST")
VERSION = "1.1.0"
OUT = os.path.join(PKG, "MANUSCRIPT.md")

RM = D["ranges_means"]
M = D["models"]
CMP = D["comparisons"]
DV = D["delta_vs_apo"]
CL = D["clash_analysis"]
RT = D["ranking_score_inversion"]
SLIP = D["pos4_contact_slip"]
BP = D["base_pairing"]
P1 = D["phase1"]
DNA = D["dna"]


def R(cond, key, fmt="{:.2f}"):
    r = RM[cond]["ranges"].get(key)
    if not r:
        return "—"
    return f"{fmt.format(r[0])}–{fmt.format(r[1])}"


def MN(cond, key, fmt="{:.2f}"):
    v = RM[cond]["means"].get(key)
    return "—" if v is None else fmt.format(v)


def f2(x):
    return "—" if x is None else f"{x:.2f}"


L = []
A = L.append


def cond_rows(cond):
    return [r for r in M if r["condition"] == cond]


A(f"# Independent computational audit of Claude Conjecture #135 — Insect Helitron 15-aa repeat code (*Erebia disa*): a three-condition, 15-model AlphaFold 3 template-free test of native vs G/C-exchanged 5′ repeat dsDNA against an apo baseline")
A("")
A(f"**Updated:** {UPDATE_TS} · **업데이트: {UPDATE_TS}** · **Version {VERSION} — local revision (not pushed; no new Release/tag/Zenodo record) of the v1.0.0 preprint** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**")
A("")
A("**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)")
A("")
A("**DOI (v1.0.0 record):** [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856); Zenodo record <https://zenodo.org/records/25711857>). This v1.1.0 is a local revision and has no new DOI.")
A("")
A("**Status:** v1.1.0 local revision of the public preprint — GitHub [jacobach5025-blip/conj135-helitron-15aa-audit](https://github.com/jacobach5025-blip/conj135-helitron-15aa-audit), v1.0.0 Release (id 500604461); Zenodo record [25711857](https://zenodo.org/records/25711857) (v1.0.0). This revision applies the 2026-12-28 independent statistical audit and a peer-review Major Revision terminology/statistics standard; it is not pushed and creates no new Release, tag, Zenodo record or DOI. The numeric AF3 build artifacts (`results/verified_numbers.json`, CSV files, figures) and `data/phase1/` snapshots are unchanged from v1.0.0; the v1.1.0 audit numbers are in `results/independent_audit_v1_1_0.json`.")
A("")
A("**Companion methodology preprint:** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162).")
A("")
A("**Audit notice:** `NOTICE.md` · **Korean PDF:** `MANUSCRIPT_KO.pdf` · **Machine-readable numbers:** `results/verified_numbers.json` (v1.0.0 AF3 build, frozen) · `results/independent_audit_v1_1_0.json` (v1.1.0 audit) · **Figures:** `figures/fig1_code_matrix_33of33.{png,pdf}`, `figures/fig2_apo_vs_dna_15models.{png,pdf}`, `figures/fig3_clash_ranking_pos4_slip.{png,pdf}`")
A("")
A("> AlphaFold Server Output Terms of Use apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.")
A("")
A("---")
A("")

# ------------------------------------------------------------------ Abstract
A("## Abstract")
A("")
A("**Single-seed pseudo-replication statement (v1.1.0, top of abstract).** Each AF3 condition is a single seed (5 diffusion samples = effectively *n* = 1 per condition; condition and seed effects are not separable). Therefore all `5/5`, `15/15` and `0/31` counts below are **exploratory descriptive separation** only, not confirmatory statistical inference.")
A("")
A(f"**Background.** Claude Conjecture #135 proposes that some insect Helitron transposases read the 5′ end of their transposon through a modular code: 15-aa protein units, whose fourth residue is His or Asn, paired to 4-bp DNA repeats whose third base is G or C (His → G, Asn → C; an Asn followed by Thr at unit position 7 is counted as G). We performed an independent computational audit: a Phase-1 re-verification of the public record from genome sequence, followed by a Phase-2 AlphaFold Server v3 (AF3) test of the 75-aa repeat array of *Erebia disa* (FamA_1) against its own 5′ repeat dsDNA.")
A("")
A(f"**Phase 1.** In *E. disa* GCA_964271725.1 (584.06 Mb, no annotation), a 6-frame ORF scan (330,957 ORFs ≥100 aa) and a Pfam PF14214 (*Helitron_like_N*) hmmsearch yielded 81 hits and 14 P-anchored array-bearing ORFs (16 raw candidates minus 2 non-P-anchored 3-unit candidates; §2.6.5). In five families and seven loci, the paired 5′ 4-bp repeat array was recovered in the same coordinate frame, and the rule (last unit aligned to first repeat) matched **{P1['matched_positions']}/{P1['total_units']} positions ({100 * P1['match_rate']:.0f}%)** — the representative FamA_1 array 5 units (`PQSNRKAVQQYTAAH` … `PQVHRECVSRYSKTH`, pos4 N,H,N,H,H) against `CTGACTGACTCACTGACTCA` (third bases G,G,C,G,C). After removing 9 duplicate positions (27.3%) from identical A and B copies, the code is **24/24 positions across 5 families**. The printed consensus core `VKKYQQKH` was absent verbatim (relaxed 6-frame regex: *E. disa* 35 / *Bupalus piniaria* 31 hits, none scoring ≥9/15; *B. piniaria* repeat matching only partial, 7/10, flagged unconfirmed). No prior independent audit was found in the searched public indexes (0 teams; scoped statement, not a priority claim). No template circularity: *E. disa* has 0 UniProt entries and no AFDB model; the only PDB Helitron transposase structure (7LCC) lacks the N-terminal 1–109 region, and STPR/FMBP-1 structures (5D23/5D2Q/5D2S) are 23-aa shape-readout repeats with no sequence homology. **Independent statistical audit (2026-12-28):** effective sample size n_eff spans 21.35 / 7.51 / 4.56 / 1.56–2.34 under increasing correlation assumptions (actual independent-event count not fixed); the Thr7 exception is applied 0 times (E. disa 33 units; B. piniaria 115 units) and is unverified; G/C-fixed post-hoc adjusted p is 0.000025 (base rule) to 0.002000 (bidirectional + global common shift); chance of complete match ranges from 1/40,000 (dedup + G/C fixed) to **1/4 (p = 0.25)** under length- and G-count-matched full-array swaps, so **coinheritance cannot be excluded (insufficient statistical power)**; *B. piniaria* cross-species reproduction is unconfirmed (representative `CCGGGGGGCC` is a palindrome: 7/10 both directions, circular-shift max 9/10, G/C-fixed p = 0.2619, circular-shift p = 0.3000; 5 same-length-deduplicated ORFs aggregate 17/33 proposed < 19/33 reverse < 26/33 unconditional G, conditional p = 0.4107; original long-read 14/17 is a separate dataset).")
A("")
A(f"**Phase 2 (3 conditions × 5 models = 15 template-free AF3 models; 1 seed per condition; single-seed pseudo-replicates, exploratory descriptive separation only).** (1) **DNA-associated change in predicted structure:** the protein Cα pLDDT rose from apo {R('apo', 'plddt_protein_CA')} to {R('native', 'plddt_protein_CA')} (native dsDNA, Δ {DV['plddt_protein_CA']['native']:+.2f}) and {R('gcex', 'plddt_protein_CA')} (G/C-exchanged dsDNA, Δ {DV['plddt_protein_CA']['gcex']:+.2f}); the within-protein PAE median fell from {R('apo', 'pae_median_AA', '{:.1f}')} Å to {R('native', 'pae_median_AA', '{:.1f}')} Å and {R('gcex', 'pae_median_AA', '{:.1f}')} Å (Δ {DV['pae_median_AA']['native']:+.2f} / {DV['pae_median_AA']['gcex']:+.2f} Å); pTM rose from {R('apo', 'ptm')} to {R('native', 'ptm')} / {R('gcex', 'ptm')}. In exploratory descriptive terms, all four confidence metrics show sample-level separation of both DNA conditions from apo (5-vs-5; exact permutation probability 1/252 only if the 5 models were exchangeable). (2) **No base-specific readout detected:** native and G/C-exchanged DNA are indistinguishable — chain-pair ipTM A–B/A–C {R('native', 'pair_iptm_A_B')} vs {R('gcex', 'pair_iptm_A_B')}; PAE A→B median {R('native', 'pae_median_A_to_B', '{:.1f}')} vs {R('gcex', 'pae_median_A_to_B', '{:.1f}')} Å; **0 of 31 compared metrics shows complete 5-vs-5 separation (exploratory descriptive)**, and the G/C-exchanged condition even has the slightly higher mean pLDDT (Cα {MN('gcex', 'plddt_protein_CA')} vs {MN('native', 'plddt_protein_CA')}; native higher in 2/25 cross pairs). In the pos4 contact-slip map, the canonical code register (residue 4 ↔ top 29, 19 ↔ 25, 34 ↔ 21, 49 ↔ 17, 64 ↔ 13) is reproduced by 0/10 DNA models; only {SLIP['totals']['n_canonical_contact']}/50 residue–model pairs contact the canonical third-base position (<4 Å), and only {SLIP['totals']['n_code_match_top_strand']}/50 match the code on the top-strand base. (3) **Global clash flag below threshold with local overlaps:** all 15/15 models report `has_clash = 0.0` (AF3 global clash criterion: >50% of a chain or >100 clashing atoms), yet all 10/10 DNA models have protein–DNA heavy-atom pairs <2.0 Å ({CL['total_sub2_pairs']} pairs; {CL['total_sub15_pairs']} <1.5 Å; minimum 0.38 Å; native 2–54 pairs, G/C-exchanged 2–10) — local overlaps below the global clash-flag threshold. (4) **`ranking_score` inversion (ranking–interface-metric mismatch):** the DNA-free apo model m0 scores 0.45, higher than every DNA complex (native max 0.40; G/C-exchanged max 0.37); under the official AF3 formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` this is an expected ranking–interface-metric mismatch, not an algorithm defect.")
A("")
A("**Scope statement.** We do not claim that the code is disproved, that the 33/33 correlation is causal, or that binding was tested. We report what the Phase-1 sequences and the 15 AF3 models actually show: the sequence-level rule is reproducible in *E. disa* (33/33; 24/24 after deduplication) but coinheritance is not excluded; AF3 shows a DNA-associated change in predicted structure of the 75-aa array irrespective of the third-base identity, and no base-specific readout or canonical register is detected in this 75-aa fragment and single-seed design.")
A("")
A("**Recommended conclusion (independent audit, kept verbatim in Korean; English rendering follows).** *E. disa에서 관찰된 완전한 서열 대응은 단순 염기 조성에 따른 무작위 기대를 크게 초과하였다. 그러나 패밀리 수준의 계통적 비독립성과 제한된 교차종 재현성으로 인해 직접적인 분자 인식 기전은 확정되지 않았다.* — ’The complete sequence correspondence observed in E. disa greatly exceeded the random expectation from simple base composition alone. However, because of phylogenetic non-independence at the family level and limited cross-species reproducibility, a direct molecular recognition mechanism is not established.’")
A("")

# ------------------------------------------------------------------ 1 Introduction
A("## 1. Introduction and scope")
A("")
A("Claude Conjecture #135 (*Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code*, Version 2, released 2026-12-17T16:20:17Z, <https://conjectures.claude.com/genome-gazing/135>, status conjecture/Open; content_sha256 `9bfca3e5…c69c95`, 32,442 B, md5 `aa9b6d8a6156b13241329357cf8f87b9`) proposes a DNA-recognition code in insect Helitrons: a 15-aa repeat unit (printed consensus `PEV[H/N]RAAVKKYQQKH`), whose fourth residue (His or Asn) matches the third base (G or C) of a 4-bp repeat at the transposon 5′ end, with the last unit aligned to the first repeat. The original post reports, among other statistics, 90 of 156 testable held-out families predicted vs 21 shuffled and 17 reversed; 52 of 79 new-assembly families; 88 of 107 species pairs varying as the rule predicts; and ESMFold2 structure modelling of 10 natural arrays with reversed and G/C-exchanged controls (results not reported).")
A("")
A("This audit has two phases. **Phase 1** re-verifies the public record from genome sequence and checks for prior independent audits and template circularity (`docs/phase1-audit-2026-12-28.md`, machine-readable snapshots in `data/phase1/`). **Phase 2** tests the structural prediction with AlphaFold Server v3: the 75-aa unit array of the *E. disa* representative FamA_1 was modelled with its native 5′ repeat dsDNA (40 bp), with a G/C-exchanged dsDNA of identical composition and structure (third bases inverted at every repeat), and alone (apo). We did not reproduce the original author's genome-wide statistics; we test one representative locus structurally. We did not run the three additional controls that Phase 1 had prepared (reversed array, unit-swap, H↔N mutant) — they are packaged as `inputs/not_executed/` and flagged NOT EXECUTED.")
A("")
A("**What is claimed and what is not.** Claimed: (i) the sequence-level H→G / N→C rule holds 33/33 across 7 *E. disa* loci; (ii) AF3 predicts a similar structure and confidence for both dsDNA complexes, irrespective of the third-base identity; (iii) the global `has_clash = 0.0` flag coexists with sub-2.0 Å local overlaps in 10/10 DNA models; (iv) the AF3 `ranking_score` ranks the apo model first (ranking–interface-metric mismatch). Not claimed: disproval of the code; causality of the 33/33 correlation (coinheritance is possible); base-specific binding; wet-lab binding; priority.")
A("")

# ------------------------------------------------------------------ 2 Phase 1
A("## 2. Phase 1 — public-record re-verification (2026-12-28)")
A("")
A("### 2.1 Prior independent audits — 0 (scoped)")
A("")
pa = P1["prior_audit"]
A("| Source | Query / scope | Result |")
A("| --- | --- | --- |")
A("| DataCite | 6 queries (`\"Claude Conjecture 135\"`, `\"genome-gazing/135\"`, `\"Claude Conjecture #135\"`, Helitron/15-residue queries) | 0 (sweep of 97 `\"Claude Conjecture\"` records: 0 for #135/Helitron) |")
A("| Zenodo API | `\"Claude Conjecture 135\"` | 0 |")
A(f"| GitHub repositories | 127 `claude conjecture` repos + 9 `genome-gazing` repos | 0 for #135; issues 0; code search HTTP 401 (unauthenticated, unverified) |")
A("| Europe PMC | 3 queries | 0 audits (1 review PPR1400184, not an audit) |")
A("| Crossref | query | 0 audits (top results = Helraiser/7LCC background only) |")
A("| OpenAlex | q1 HTTP 200 total 0; q2–q4 HTTP 429 | 0 / 429 recorded only |")
A("| Web search | 2 queries | 0 audit hits (grant mirror, LessWrong Elo mention only) |")
A("")
A(f"Verdict: prior dedicated audits = 0 within the searched public indexes (checked {pa.get('checked_kst', '2026-12-28 16:20–16:45 KST')}); this is a scoped index statement, not a priority claim.")
A("")
A("### 2.2 Sequence recovery — *E. disa* GCA_964271725.1")
A("")
A("| Step | Result |")
A("| --- | ---: |")
A(f"| Genome | *Erebia disa* GCA_964271725.1, 584.06 Mb, 46 sequences, no annotation |")
A(f"| 6-frame ORFs ≥100 aa | 330,957 |")
A(f"| Pfam PF14214 (`Helitron_like_N`) hmmsearch hits (E ≤ 1e-3) | 81 |")
A("| 15-aa period-15 array-bearing ORFs (P-anchored; 16 raw candidates − 2 non-P-anchored 3-unit; §2.6.5) | 14 |")
A("| After duplicate removal (identical A and B copies) | 24/24 positions (5 families) |")
A(f"| Loci with a matched 5′ 4-bp repeat array (5 families) | 7 |")
A(f"| Matched unit ↔ repeat positions | {P1['matched_positions']}/{P1['total_units']} ({100 * P1['match_rate']:.0f}%) |")
A("")
A("The printed consensus core `VKKYQQKH` (`PEV[H/N]RAAVKKYQQKH`) does not occur verbatim in *E. disa* or *B. piniaria*: a codon-degenerate regex search gave 0 hits, and a relaxed 6-frame regex (`[VILM][RK][RK][YF][QE][QE][RK][HKRN]`) gave 35 (*E. disa*) and 31 (*B. piniaria*) random-level hits, none scoring ≥9/15. *E. disa* units are divergent (e.g., `PQSNRKAVQQYTAAH`, `PQVHQEAVQRYTVTH`). *B. piniaria* (GCA_977969895.1; 385,375 ORFs, 45 PF14214 hits, 18 array-bearing ORFs) has units closer to the printed consensus (`PEVHRESVKKYTSSK`, `PQVNRDAVKKYRSNK`, `PEVNRAAVKKYTSSK` …), but repeat-array matching was only partial in this pass (representative 7/10) and is reported as unconfirmed (`[미확인]`).")
A("")
A("### 2.3 The 33/33 H→G / N→C code matrix")
A("")
A("Rule: the last 15-aa unit is aligned to the first 4-bp repeat; His → G, Asn → C; an Asn with Thr at unit position 7 is counted as G (this exception is applied 0 times in the 33 units and 115 B. piniaria units; §2.6.2). Table 1 lists all seven loci, re-derived from `data/phase1/GCA_964271725.1_representative_families.json` by `scripts/01_analyze_af3_15models.py`. After deduplication of identical copies (9 positions; 27.3%) the same rule gives **24/24 across 5 families**.")
A("")
A("**Table 1.** Phase-1 code matrix — 5 *E. disa* families / 7 loci, 33 unit↔repeat positions, 33/33 matched.")
A("")
A("| Family | ORF (chrom\\|strand\\|frame\\|aa0\\|aa1) | ORF aa | Units | pos4 (N→C) | Predicted 3′ (5′→3′) | Observed 3′ (5′→3′) | Match | Array (+ genomic coords) |")
A("| --- | --- | ---: | ---: | --- | --- | --- | :-: | --- |")
for f in P1["families"]:
    A(f"| **{f['id']}** | `{f['orf']}` | {f['orf_len_aa']} | {f['n_units']} | {f['pos4_NtoC']} | **{f['predicted_3rd_5to3']}** | **{f['observed_3rd_5to3']}** | **{f['match']}** | `{f['array']}` ({f['array_genomic_plus'][0]}–{f['array_genomic_plus'][1]}) |")
A(f"| **Total** | | | **{P1['total_units']}** | | | | **{P1['matched_positions']}/{P1['total_units']} (100%)** | {P1['total_loci']} loci / 5 families |")
A("")
A("Representative FamA_1 (AF3 input; ORF `OZ186320.1|-|2|5650704|5651738`, 1034 aa; array aa 428–502; 5′ array at genomic + strand 2,201,111–2,201,131):")
A("")
A("- Protein 75 aa: `" + D["protein"]["sequence"] + "`")
A("- Units (N→C): " + " · ".join(f"U{i+1} `{u}`" for i, u in enumerate(D["protein"]["units"])))
A(f"- Repeat array (5′→3′ top strand): 5′ flank `{DNA['native']['flank5']}` + `{DNA['native']['repeat']}` + 3′ flank `{DNA['native']['flank3']}`; third bases at top positions 13, 17, 21, 25, 29 = **{DNA['native']['third_bases_5to3']}**.")
A(f"- G/C-exchanged repeat array: `{DNA['gcex']['repeat']}` (third bases **{DNA['gcex']['third_bases_5to3']}**); identical composition, flanks and duplex length.")
A("")
A("**Self-refutation of Phase 1.** (i) The sample is one species (*E. disa*, with *B. piniaria* only partial); the original genome-wide statistics (90/156 etc.) were not recomputed. (ii) Only complete intact ORFs were used, without exon-less/exon-bearing distinction. (iii) A match was counted only where repeat number = unit number (the original also allows repeat = unit + 1). (iv) A 33/33 match has a naive chance of 2⁻³³, but repeat array and units could be coinherited in the same lineage — the correlation is not evidence of protein–DNA recognition (the original post states the same limitation).")
A("")
A("### 2.4 Template circularity — none")
A("")
tc = P1["template_circularity"]
A("| Item | Status |")
A("| --- | --- |")
A(f"| UniProt *E. disa* (taxon 1664817) | **0 entries** → no AFDB model for these sequences |")
A("| PDB 'Helitron transposase' | **1 entry: 7LCC** (bat Helraiser + LTS, cryo-EM 3.66 Å); modelled residues **110–1495**, N-terminal **1–109 unresolved** (STPR-like region) |")
A("| STPR / FMBP-1 precedents | **5D23** (1.95 Å, 13-bp DNA), **5D2Q** (2.40 Å, 20-bp DNA), **5D2S** (2.20 Å, 18-bp DNA): 23-aa repeats (2-aa linker + 21-aa helix), 4 bp per repeat, mainly **shape** readout along the major groove; no sequence homology to 15-aa units |")
A("| Verdict | No template circularity (AF3 `useStructureTemplate: false`; 0 `templates/` dirs; 0 `_ma_template` rows in 15/15 mmCIF) |")
A("")
A("Caution from the STPR precedent: an all-alpha repeat array can sit on dsDNA by shape alone, independent of base identity. For this reason a G/C-exchanged DNA control (identical composition, third bases inverted) was included alongside the native complex and an apo baseline.")
A("")
A("### 2.5 AF3 input design (6 inputs; 3 executed)")
A("")
A("All inputs: `dialect: alphafoldserver`, `version: 3`, top-level 1-element list, single string `modelSeeds`, all `proteinChain.useStructureTemplate: false`, DNA top/bottom chains reverse complements, name/file stem `[A-Za-z0-9_]+`. 40-nt top strand = 10-nt 5′ flank `GCTGCTCGTG` + 20-nt repeat array + 10-nt 3′ flank `TTGATCACCT`; bottom = reverse complement. **`useStructureTemplate: false` denotes template blocking at inference time: MSA and learned memory are retained** (this is not a parametric-memory-free prediction).")
A("")
A("| Key | Seed | File | Protein + DNA → tokens | Design | Status |")
A("| :-: | ---: | --- | --- | --- | --- |")
A("| **N** | 135001 | `af3_135_native_array_native_dsDNA.json` | 75 + 40 + 40 → **155** | FamA_1 array + native dsDNA (third bases GGCGC = code) | **EXECUTED** (`af3_native_native/`) |")
A("| **G** | 135002 | `af3_135_native_array_GCexchanged_dsDNA.json` | 75 + 40 + 40 → **155** | FamA_1 array + G/C-exchanged dsDNA (third bases CCGCG ≠ code) | **EXECUTED** (`af3_native_GCexchanged/`) |")
A("| **A** | 135006 | `af3_135_native_array_apo.json` | 75 → **75** | FamA_1 array alone | **EXECUTED** (`af3_native_apo/`) |")
A("| — | 135003 | `inputs/not_executed/af3_135_reversed_array_native_dsDNA.json` | 155 | array reversed (U5→U1) + native dsDNA | NOT EXECUTED |")
A("| — | 135004 | `inputs/not_executed/af3_135_unitswap_array_native_dsDNA.json` | 155 | unit-swap [U2,U1,U4,U3,U5] + native dsDNA | NOT EXECUTED |")
A("| — | 135005 | `inputs/not_executed/af3_135_HNmutant_array_native_dsDNA.json` | 155 | H↔N mutant array (pos4 H,N,H,N,N) + native dsDNA | NOT EXECUTED |")
A("")
A("Phase-1 input validation: 6/6 files valid, 0 errors (`data/phase1/inputs_validation.json`). The three unexecuted inputs are included (flagged) for reproducibility but contribute no models to this audit.")
A("")


# ------------------------------------------------------------------ 2.6 Independent audit (v1.1.0)
A("### 2.6 Independent statistical audit (2026-12-28) — ancestry, overfitting, chance and reproducibility")
A("")
A("An independent statistical and reproducibility audit of the v1.0.0 GitHub JSON snapshots (6 files, SHA-256 checked) recomputed the Phase-1 claims; the numbers are recorded in `results/independent_audit_v1_1_0.json`. The raw snapshots in `data/phase1/` are unchanged (no tampering).")
A("")
A("#### 2.6.1 Common ancestry, duplicate removal and effective sample size")
A("")
A("**Table 7.** Family coordinates and code patterns (amino-acid positions 4 and 7 excluded from family similarity).")
A("")
A("| Family | Coordinates | Observed pattern | Identical copies |")
A("| --- | ---: | --- | --- |")
A("| **A** | 2 | `GGCGC` | yes — FamA_1 and FamA_2 have identical protein and DNA arrays |")
A("| **B** | 2 | `GGCG` | yes — FamB_1 and FamB_2 have identical protein and DNA arrays |")
A("| **C** | 1 | `GCGCC` | — |")
A("| **G** | 1 | `GCCGC` | — |")
A("| **F** | 1 | `CCGGG` | — |")
A("")
A("- **5 families, 7 loci.** Original observation 33/33; duplicate copies add 9 positions (27.3%; A 5 + B 4); after deduplication **24/24 positions across 5 families**. Both counts are reported side by side.")
A("- **Effective sample size sensitivity (`n_eff`)**: identical copies only with complete correlation **21.35**; within-family additional correlation 0.5 **7.51**; family treated as one event **4.56**; common evolutionary-branch model **1.56–2.34** (two distance metrics, sensitivity analysis). The actual number of phylogenetically independent events cannot be fixed from the current data.")
A("")
A("#### 2.6.2 Thr7 exception rule (Asn→G) and overfitting audit")
A("")
A("- **Application cases: 0 in *E. disa* 33 units; 0 in *B. piniaria* 115 units.** Removing the Asn+Thr7→G exception keeps 33/33 unchanged; the exception rule itself is **unverified** (pre-specified in the original post but never applied).")
A("- Post-hoc search adjusted *p*, conditional on the per-family G/C count: base rule **0.000025**; Thr7 exception selection **0.000025**; other 14 positions × 20 residues exception **0.000025**; all binary mapping tables **0.000075**; bidirectional alignment **0.000150**; bidirectional + global common shift **0.002000**.")
A("- The base H/N rule has a strong order correspondence, but the Thr7 exception is unverified; genome-wide candidate-selection and boundary-search corrections cannot be computed from public data alone.")
A("")
A("#### 2.6.3 Exact chance probabilities and failure to exclude coinheritance")
A("")
A("**Table 8.** Null models and probability of complete match.")
A("")
A("| Null model | Probability of complete match |")
A("| --- | ---: |")
A("| Independent 33 binary trials | 1/8,589,934,592 |")
A("| G/C ratio fixed per 7 coordinates | 1/1,600,000 |")
A("| Deduplication + G/C ratio fixed | 1/40,000 |")
A("| 4-bp motif background fixed | 1/5,760 |")
A("| Per-family independent circular shift | 1/2,500 |")
A("| Common circular shift across all families | 1/20 |")
A("| Length-based family full-array swap | 1/24 |")
A("| Length- and G-count-matched full-array swap (A↔F, C↔G, B fixed: only 4 assignments) | **1/4 (p = 0.25)** |")
A("")
A("**Direction and shift controls:** original direction **33/33 (24/24 dedup)**; reverse **15/33 (10/24)**; left shift by 1 nt **11/33 (8/24)**; right shift by 1 nt **11/33 (8/24)**.")
A("")
A("**Verdict:** the simple G/C chance explanation is conditionally rejected and position-specific order correspondence is strong, but **excluding coinheritance fails (p = 0.25; insufficient statistical power)**.")
A("")
A("#### 2.6.4 *B. piniaria* cross-species reproducibility — unconfirmed")
A("")
A("- Representative 7/10: predicted `CCGGGGGGCC` is a **palindrome** → reverse also 7/10; best circular shift **9/10**; G/C-fixed exact test **p = 0.2619**; circular-shift test **p = 0.3000**.")
A("- Across the 18 ORFs in the repository, removing same-length duplicates leaves **5 ORFs** (33 positions): proposed code **17/33** < reverse **19/33** < unconditional G prediction **26/33** (composition-based random expectation 15.5/33; aggregate conditional **p = 0.4107**).")
A("- The separate *B. piniaria* long-read result reported by the original hypothesis (**14/17**) is a distinct dataset and is kept separate from this assembly-based analysis.")
A("")
A("#### 2.6.5 Internal reproducibility noise — reconciliation (16 vs 14 ORFs; 4/7)")
A("")
A("- `data/phase1/GCA_964271725.1_array_loci_analysis.json` (early 08 scan) lists **16** candidate array-bearing ORFs. Two (`OZ186311.1|+|2|2479737|2481458`, `OZ186327.1|+|1|2025496|2027419`) are 3-unit non-P-anchored candidates (`TSIGGNPISRYGIPE…`); removing them gives the report's **14 P-anchored** array-bearing ORFs (= 7 final loci + 7 unconfirmed arrays).")
A("- The early strict CT[GC]A repeat list matches the final full repeat array in **4/7** loci (FamA_1, FamA_2, FamB_1, FamB_2); FamC, FamG and FamF contain TTCA/GTCA and were captured only by the final P-anchored array extraction.")
A("- All **7/7** final unit cuts differ from the early offset-based cuts (phase +5 aa for A/B, +7 aa for G, −5 aa for F; FamC truncated at 4 units). Boundary re-alignment and repeat-definition change explain the differences, but the full selection history cannot be reconstructed, so the magnitude of selection bias is **undetermined**.")
A("- Raw JSON snapshots were not altered; the detailed reconciliation is in the v1.1.0 addendum to `docs/phase1-audit-2026-12-28.md`.")
A("")
A("#### 2.6.6 Recommended conclusion (kept verbatim)")
A("")
A("> E. disa에서 관찰된 완전한 서열 대응은 단순 염기 조성에 따른 무작위 기대를 크게 초과하였다. 그러나 패밀리 수준의 계통적 비독립성과 제한된 교차종 재현성으로 인해 직접적인 분자 인식 기전은 확정되지 않았다.")
A("")
A("*English rendering:* The complete sequence correspondence observed in *E. disa* greatly exceeded the random expectation from simple base composition alone. However, because of phylogenetic non-independence at the family level and limited cross-species reproducibility, a direct molecular recognition mechanism is not established.")
A("")
# ------------------------------------------------------------------ 3 Phase 2
A("## 3. Phase 2 — AF3 3 conditions × 5 models = 15 models (all template-free)")
A("")
A("### 3.1 Chain verification and template-free status")
A("")
A("Every model was verified from its output mmCIF and full-data JSON (not assumed from the input order): **chain A** CA sequence = the 75-aa FamA_1 array; **chain B** P-sequence = the 40-nt DNA top strand; **chain C** P-sequence = the 40-nt bottom strand (DNA jobs); token counts A=75, B=40, C=40 (DNA jobs) / A=75 (apo); atom counts A=628. Output chain order equals submitted order in all three jobs (no AF3 chain rearrangement). Template-free: 3/3 job requests `useStructureTemplate: false` — **template blocking at inference time (MSA and learned memory are retained)** — 0 `templates/` directories, **0 `_ma_template` rows in 15/15 mmCIF**, `_ma_template = 0` per model (`results/verified_numbers.json → af3_design`).")
A("")
A("**DNA duplex integrity.** In all 10 DNA models the two DNA strands form a duplex: 40/40 Watson–Crick base pairs (B–C heavy-atom base–base distance <4.0 Å and a canonical WC H-bond atom pair <4.0 Å; mean minimum base–base distance " + f"{BP['native']['mean_min_base_dist_range']} Å native, {BP['gcex']['mean_min_base_dist_range']} Å G/C-exchanged" + "), with chain-pair ipTM B–C " + R("native", "pair_iptm_B_C") + " / " + R("gcex", "pair_iptm_B_C") + " and PAE minimum B→C " + R("native", "pae_min_B_to_C") + " / " + R("gcex", "pae_min_B_to_C") + " Å.")
A("")
A("### 3.2 DNA-associated change in predicted structure of the 75-aa array (apo → +DNA; exploratory descriptive)")
A("")
A("**Table 2.** Per-condition ranges (5 models) and apo-relative mean differences. `pLDDT_CA` = mean Cα pLDDT over residues 1–75; `pLDDT_all` = all-atom mean; `AA_PAE median` = median of the 75 × 75 within-protein PAE block; Δ = condition mean − apo mean.")
A("")
A("| Metric (5-model range) | **N** native dsDNA | **G** G/C-exchanged dsDNA | **A** apo | Δ vs apo (N / G) | Separation vs apo |")
A("| --- | ---: | ---: | ---: | ---: | --- |")
for key, lab, fmt in [("plddt_protein_CA", "protein Cα pLDDT", "{:.2f}"),
                       ("plddt_protein_all", "protein all-atom pLDDT", "{:.2f}"),
                       ("pae_median_AA", "within-protein PAE median (Å)", "{:.1f}"),
                       ("ptm", "pTM", "{:.2f}"),
                       ("ranking_score", "ranking_score", "{:.2f}")]:
    sepn = CMP["native_vs_apo"].get(key, {})
    sepg = CMP["gcex_vs_apo"].get(key, {})
    sep = "descriptive 5-vs-5" if (sepn.get("complete_separation") and sepg.get("complete_separation")) else "no"
    if key == "ranking_score":
        sep = "no (overlap: apo m0 = 0.45)"
    if key == "plddt_protein_CA":
        A(f"| **{lab}** | **{R('native', key, fmt)}** | **{R('gcex', key, fmt)}** | **{R('apo', key, fmt)}** | **{DV['plddt_protein_CA']['native']:+.2f} / {DV['plddt_protein_CA']['gcex']:+.2f}** | {sep} |")
    elif key == "pae_median_AA":
        A(f"| **{lab}** | **{R('native', key, fmt)}** | **{R('gcex', key, fmt)}** | **{R('apo', key, fmt)}** | **{DV['pae_median_AA']['native']:+.2f} / {DV['pae_median_AA']['gcex']:+.2f}** | {sep} |")
    elif key == "ptm":
        A(f"| **{lab}** | **{R('native', key, fmt)}** | **{R('gcex', key, fmt)}** | **{R('apo', key, fmt)}** | **{DV['ptm']['native']:+.3f} / {DV['ptm']['gcex']:+.3f}** | {sep} |")
    elif key == "ranking_score":
        A(f"| {lab} | {R('native', key, fmt)} | {R('gcex', key, fmt)} | {R('apo', key, fmt)} | {DV['ranking_score']['native']:+.3f} / {DV['ranking_score']['gcex']:+.3f} | {sep} |")
    elif key == "plddt_protein_all":
        A(f"| {lab} | {R('native', key, fmt)} | {R('gcex', key, fmt)} | {R('apo', key, fmt)} | {DV['plddt_protein_all']['native']:+.2f} / {DV['plddt_protein_all']['gcex']:+.2f} | {sep} |")
    else:
        A(f"| {lab} | {R('native', key, fmt)} | {R('gcex', key, fmt)} | {R('apo', key, fmt)} | — | {sep} |")
A("")
A(f"Both dsDNA conditions show a **DNA-associated change in predicted structure** relative to apo in all 5 models each — an increase in predicted confidence (Cα pLDDT +{DV['plddt_protein_CA']['native']:.2f} / +{DV['plddt_protein_CA']['gcex']:.2f}; within-protein PAE median {DV['pae_median_AA']['native']:+.2f} / {DV['pae_median_AA']['gcex']:+.2f} Å; pTM +{DV['ptm']['native']:.3f} / +{DV['ptm']['gcex']:.3f}). In exploratory descriptive terms, sample-level separation (5-vs-5) is seen for pLDDT_CA, pLDDT_all, AA_PAE median and pTM; exact one-sided permutation probability 1/252 applies only under an exchangeability assumption (two-sided 2/252). Models are single-seed pseudo-replicates (one seed per condition; condition and seed effects not separable), so this is exploratory descriptive separation only, not a confirmatory significance test.")
A("")
A("### 3.3 Native vs G/C-exchanged DNA — no base-specific readout detected (exploratory descriptive)")
A("")
A("**Table 3.** Interface and confidence metrics (5-model ranges). None of the 31 metrics compared between native and G/C-exchanged DNA shows complete 5-vs-5 separation (`comparisons.native_vs_gcex`).")
A("")
A("| Metric (5-model range) | **N** native dsDNA | **G** G/C-exchanged dsDNA | native > G/C in 25 cross pairs |")
A("| --- | ---: | ---: | ---: |")
for key, lab, fmt in [
    ("pair_iptm_A_B", "chain-pair ipTM A–B (protein–top strand)", "{:.2f}"),
    ("pair_iptm_A_C", "chain-pair ipTM A–C (protein–bottom strand)", "{:.2f}"),
    ("pair_iptm_B_C", "chain-pair ipTM B–C (duplex strands)", "{:.2f}"),
    ("pae_min_A_to_B", "PAE min A→B (Å)", "{:.1f}"),
    ("pae_median_A_to_B", "PAE median A→B (Å)", "{:.1f}"),
    ("pae_min_A_to_C", "PAE min A→C (Å)", "{:.1f}"),
    ("pae_median_A_to_C", "PAE median A→C (Å)", "{:.1f}"),
    ("plddt_protein_CA", "protein Cα pLDDT", "{:.2f}"),
    ("plddt_protein_all", "protein all-atom pLDDT", "{:.2f}"),
    ("plddt_dna_all", "DNA all-atom pLDDT", "{:.2f}"),
    ("contacts_lt4", "protein–DNA atom pairs <4.0 Å", "{:.0f}"),
    ("contacts_lt2", "protein–DNA atom pairs <2.0 Å", "{:.0f}"),
    ("min_prot_dna_dist", "minimum protein–DNA distance (Å)", "{:.2f}"),
    ("n_contact_res", "contact residues <4.0 Å", "{:.0f}"),
    ("n_contact_top_repeat", "repeat-array nucleotides contacted (top positions 11–30)", "{:.0f}"),
    ("n_pos4_canonical_contact", "pos4 residues contacting the canonical third-base position", "{:.0f}"),
]:
    c = CMP["native_vs_gcex"][key]
    A(f"| {lab} | {R('native', key, fmt)} | {R('gcex', key, fmt)} | {c['n_cross_pairs_a_gt_b']}/25 |")
A("")
A(f"All ranges overlap. The G/C-exchanged DNA shows at least as high predicted confidence and interface metrics as the native DNA (mean Cα pLDDT {MN('gcex', 'plddt_protein_CA')} vs {MN('native', 'plddt_protein_CA')}; native higher in only 2/25 cross pairs; contacts <4 Å mean {MN('native', 'contacts_lt4', '{:.1f}')} vs {MN('gcex', 'contacts_lt4', '{:.1f}')}). The interface prediction confidence for the protein–DNA pair is low in both conditions (ipTM 0.06–0.08) and identical within rounding, while the DNA duplex itself is modelled with high interface prediction confidence (B–C ipTM 0.31–0.36).")
A("")
A("### 3.4 The pos4 (His/Asn) contact-slip map")
A("")
A("For each of the five pos4 residues (4 N, 19 H, 34 N, 49 H, 64 H) the nearest DNA base (sidechain heavy atom vs base ring atom, either strand) was mapped to top-strand coordinates. Canonical alignment by the code: residue 4 (U1) ↔ repeat 5 top 29, 19 (U2) ↔ 25, 34 (U3) ↔ 21, 49 (U4) ↔ 17, 64 (U5) ↔ 13. Full 50-row table: `results/pos4_contact_slip_map.csv` and Figure 3C.")
A("")
A("**Table 4.** pos4 nearest-base top-strand positions per model (canonical = [29, 25, 21, 17, 13]; offsets = nearest − canonical; slope = linear fit of nearest position vs unit index, nt per unit; polarity = sign of slope relative to the top strand).")
A("")
A("| Model | nearest top positions (res 4,19,34,49,64) | offsets vs canonical | slope | polarity | canonical contacts (<4 Å) | code match (top strand / contacted base) |")
A("| --- | --- | --- | ---: | --- | :-: | :-: |")
for k, v in SLIP["per_model"].items():
    cond, mm = k.rsplit("_m", 1)
    r = [x for x in M if x["condition"] == cond and x["model"] == int(mm)][0]
    pol = "antiparallel" if v["polarity"] == "antiparallel_to_top_strand" else "parallel"
    A(f"| {cond} m{mm} | {v['nearest_top_positions']} | {v['offsets_vs_canonical']} | {v['slope']:+.2f} | {pol} | {v['n_canonical_contact']} | {v['n_code_match_top_strand']} / {v['n_code_match_contacted_base']} |")
A("")
tot = SLIP["totals"]
A(f"Across the 10 DNA models and 50 pos4 residue–model pairs, only **{tot['n_canonical_contact']}/50** contact the canonical third-base position (<4.0 Å; native m2 N4 at 2.92 Å and G/C-exchanged m4 N34 at 3.82 Å). The code matches the top-strand base in **{tot['n_code_match_top_strand']}/50** (native m2 N4 only) and the contacted base in **{tot['n_code_match_contacted_base']}/50** (native m2 N4; G/C-exchanged m4 N34 via the bottom-strand C) — i.e., the single 'match' in the G/C-exchanged condition is on the opposite strand and is not a base-specific signal. The register slips by 0–20 nt relative to canonical and the polarity flips ({tot['n_models_parallel_to_top_strand']} models parallel / {tot['n_models_antiparallel_to_top_strand']} antiparallel to the top strand: native 4 antiparallel + 1 parallel; G/C-exchanged 1 antiparallel + 4 parallel). No model reproduces the canonical register; the contacting base slips from residue to residue within each model.")
A("")
A("### 3.5 Global `has_clash = 0.0` flag vs recomputed <2.0 Å local overlaps — local overlaps below the global clash-flag threshold")
A("")
A("**Table 5.** AF3 summary flag vs recomputed protein–DNA heavy-atom overlaps per condition (linear heavy-atom pairs; apo has no DNA).")
A("")
A("| Condition | has_clash = 0 | models with min dist <2.0 Å | models with min dist <1.5 Å | pairs <2.0 Å (sum) | pairs <1.5 Å (sum) | min distance range (Å) | pairs per model |")
A("| --- | :-: | :-: | :-: | ---: | ---: | --- | :-: |")
for cond in ["native", "gcex", "apo"]:
    b = CL["by_condition"][cond]
    A(f"| {cond} | {b['n_models_has_clash_0']}/{b['n_models']} | {b['n_models_min_dist_lt2']}/{b['n_models']} | {b['n_models_min_dist_lt1_5']}/{b['n_models']} | {b['sub2_pairs_total']} | {b['sub15_pairs_total']} | {('–'.join(f'{x:.2f}' for x in b['min_prot_dna_dist_range']) if b['min_prot_dna_dist_range'] else '—')} | {('–'.join(f'{x:.0f}' for x in b['sub2_pairs_range']) if b['sub2_pairs_range'] else '—')} |")
A(f"| **Total** | **{CL['n_models_has_clash_0']}/15** | **{CL['n_models_min_dist_lt2']}/10 DNA** | **{CL['n_models_min_dist_lt1_5']}/10 DNA** | **{CL['total_sub2_pairs']}** | **{CL['total_sub15_pairs']}** | **0.38** | 2–54 |")
A("")
A("**Definition of the AF3 `has_clash` flag (global clash criterion):** a model is flagged only when a clash involves more than 50% of the residues of a chain or more than 100 clashing atoms. A value of `0.0` in all 15/15 models therefore means only that this global threshold was not crossed; it does not exclude local protein–DNA heavy-atom overlaps. Here 10/10 DNA models contain **local overlaps below the global clash-flag threshold** (143 pairs <2.0 Å; 53 <1.5 Å; minimum 0.38 Å).")
A("")
A("Top overlap residues (all <2.0 Å atom pairs, both DNA conditions): " + ", ".join(f"res {r} ({n} pairs)" for r, n in CL["sub2_pair_residue_top"][:10]) + ". Minimum distance example: " + "; ".join(f"{e['protein_res']} {e['protein_aa']}–{e['dna_chain']}{e['dna_res']} {e['dna_comp']} {e['dist']} Å" for e in CL["sub2_residue_top_examples"][:3]) + ". The `has_clash` summary flag is 0.0 in all 15 models because the global clash threshold is not crossed; it does not report these local overlaps below the global clash-flag threshold.")
A("")
A("### 3.6 `ranking_score` inversion — a ranking–interface-metric mismatch (not an algorithm defect)")
A("")
A("**Table 6.** AF3 `ranking_score` per model.")
A("")
A("| Condition | m0 | m1 | m2 | m3 | m4 | max |")
A("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
for cond in ["apo", "native", "gcex"]:
    v = [x["ranking_score"] for x in RT["by_condition"][cond]]
    A(f"| {cond} | " + " | ".join(f"{x:.2f}" for x in v) + f" | **{max(v):.2f}** |")
A("")
A(f"The highest `ranking_score` among all 15 models belongs to the DNA-free **apo m0 ({RT['apo_m0_ranking_score']:.2f})**, above the best native dsDNA complex (0.40) and the best G/C-exchanged complex (0.37); apo m0 outranks {RT['n_dna_models_beaten_by_apo_m0']}/{RT['n_dna_models']} DNA complex models. The official AF3 ranking score is `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`. Because the DNA-free apo model has a higher pTM and fraction_disordered, this ordering is an expected **ranking–interface-metric mismatch**, not an algorithm defect; interface metrics (chain-pair ipTM and PAE) are reported separately. Ranking-based model selection would nevertheless pick the ligand-free model.")
A("")
A("### 3.7 Figures")
A("")
A("- Figure 1 — `figures/fig1_code_matrix_33of33.png`: Phase-1 33/33 code matrix, repeat arrays with third bases, genome funnel, verification summary.")
A("- Figure 2 — `figures/fig2_apo_vs_dna_15models.png`: apo vs native vs G/C-exchanged — pLDDT, AA_PAE, pTM, chain-pair ipTM, PAE A→strand, DNA pLDDT.")
A("- Figure 3 — `figures/fig3_clash_ranking_pos4_slip.png`: global `has_clash` flag vs local overlaps below the global threshold, `ranking_score` inversion, pos4 contact-slip map. (Figure files are unchanged from v1.0.0.)")
A("")

# ------------------------------------------------------------------ 4 Discussion
A("## 4. Discussion and honest interpretation")
A("")
A("1. **The sequence-level rule is real in this sample, but correlative — and coinheritance is not excluded.** The 33/33 match across 7 *E. disa* loci (5 families), re-derived from the genome, confirms the pattern of the conjecture; after removing 9 duplicate positions from identical A and B copies it is **24/24 across 5 families**. The independent audit finds that simple G/C chance is conditionally rejected (e.g., 1/40,000 with dedup + G/C fixed; 1/5,760 with 4-bp motif background; 1/2,500 with per-family independent circular shift) and that the position-specific order correspondence is strong. However, when length- and G-count-matched full-array swaps are allowed, only 4 assignments exist and **p = 0.25**, so **excluding coinheritance fails for lack of statistical power**; the effective sample size is n_eff 21.35 / 7.51 / 4.56 / 1.56–2.34 depending on the correlation model, and the true number of independent events is unknown. The Thr7 exception is applied 0 times (33 E. disa units; 115 B. piniaria units) and remains unverified. The original post notes coinheritance as a limitation as well.")
A("2. **AF3 shows a DNA-associated change in predicted structure of the 75-aa array.** Adding either dsDNA is associated with an increase in predicted confidence (Cα pLDDT 64.7–65.4 → 72.4–74.5 / 74.1–75.3; within-protein PAE median 19.6–21.4 → 6.9–7.2 / 6.9–7.3 Å; pTM 0.25–0.27 → 0.31–0.32) in all 5 models per condition. Because each condition is a single seed (5 diffusion samples = effectively n = 1 per condition; condition and seed effects not separable), this is exploratory descriptive separation and supports only the weak statement that the array shows a DNA-associated change in predicted structure.")
A("3. **No base-specific readout is detected (exploratory descriptive).** If the code were read as proposed, the native dsDNA should be preferred over the G/C-exchanged dsDNA at the canonical register. Instead: no metric of 31 shows complete 5-vs-5 separation; the G/C-exchanged condition has a slightly higher mean pLDDT; the canonical register is reproduced by 0/10 models; only 2/50 pos4 residue instances contact the canonical third-base position, and the code letters match in 1/50 (native) and 1/50 (G/C-exchanged, via the opposite strand). The peptide sits in the groove with a register that slips and flips polarity among models — consistent with the STPR shape-readout caution (5D23/5D2Q/5D2S), not with base-specific readout in this 75-aa fragment. Interface prediction confidence (chain-pair ipTM 0.06–0.08) is low in both conditions.")
A("4. **Why this is not a disproof.** The modelled fragment is only 75 aa (5 units); the full FamA_1 ORF is 1034 aa (FamA_2 1863 aa carries a PIF1 helicase domain and the identical array). AF3 was run with a single seed per condition (5 diffusion samples = pseudo-replicates, effective n = 1 per condition; condition and seed effects not separable), and only 3 of 6 designed conditions were executed — the reversed-array, unit-swap and H↔N mutant controls (seeds 135003–135005) were not run. AF3 does not report binding affinity and does not prove or disprove binding; the duplex is short (40 bp, 20-bp repeat array); no wet-lab data exist.")
A("5. **Methodological findings.** (i) `has_clash = 0.0` uses a global clash criterion (>50% of a chain or >100 clashing atoms) and was returned in 15/15 models although 10/10 DNA models contain sub-2.0 Å protein–DNA heavy-atom overlaps (143 pairs; 53 <1.5 Å; minimum 0.38 Å) — local overlaps below the global clash-flag threshold, so the flag cannot be used as evidence of a clash-free model. (ii) `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` was highest for the apo m0 model (0.45), above both DNA complexes — an expected ranking–interface-metric mismatch, not an algorithm defect. (iii) Interpreting a DNA-associated change in predicted structure without a composition- and structure-matched base-exchange control would have been misleading: the G/C-exchanged control shows an equally large change in predicted confidence. (iv) `useStructureTemplate: false` blocks templates only at inference time; MSA and learned memory are retained.")
A("")

# ------------------------------------------------------------------ 5 Limitations
A("## 5. Limitations and self-refutation")
A("")
A("1. Single *E. disa* representative (FamA_1, 75 aa); full-length transposase and other species/families were not modelled.")
A("2. **Single-seed pseudo-replication:** one seed per condition; the 5 diffusion samples per condition are pseudo-replicates (effectively n = 1 per condition; condition and seed effects are not separable), not biological replicates. All 5/5, 15/15 and 0/31 counts are exploratory descriptive separation only; no confirmatory significance test is claimed.")
A("3. Only 3 of 6 prepared conditions executed; reversed, unit-swap, H↔N mutant controls are packaged as NOT EXECUTED.")
A("4. The 40-bp dsDNA contains a 20-bp repeat array (5 repeats) flanked by 10 bp each side; longer DNA or the full transposon end could change the register.")
A("5. AF3 outputs do not measure affinity; a negative readout does not refute the conjecture; a positive readout would not have proven binding.")
A("6. Phase-1 statistics of the original post (90/156, 52/79, 88/107 etc.) were not recomputed. *B. piniaria* cross-species reproduction is unconfirmed: the representative predicted string `CCGGGGGGCC` is a palindrome (7/10 both directions; circular-shift max 9/10; G/C-fixed p = 0.2619; circular-shift p = 0.3000), and 5 same-length-deduplicated ORFs aggregate 17/33 proposed < 19/33 reverse < 26/33 unconditional G (conditional p = 0.4107; original long-read 14/17 is a separate dataset).")
A("7. Prior-audit search is scoped to the named public indexes (GitHub code search was unauthenticated/401; OpenAlex q2–q4 returned HTTP 429).")
A("8. **Phylogenetic non-independence and effective sample size:** 9 of 33 positions (27.3%) are identical A/B copies; after deduplication 24/24 across 5 families remain. n_eff is 21.35 / 7.51 / 4.56 / 1.56–2.34 under increasing correlation assumptions, and the number of independent evolutionary events cannot be fixed from current data. Excluding coinheritance fails (p = 0.25 under length- and G-count-matched full-array swaps; insufficient statistical power).")
A("9. **Thr7 exception rule unverified:** Asn+Thr7→G is applied 0 times in 33 E. disa units and 115 B. piniaria units; removing it keeps 33/33, but the pre-specified exception itself is unverified (post-hoc adjusted p 0.000025–0.002000 under G/C-fixed search).")
A("10. **Selection bias undetermined:** the early `array_loci_analysis.json` lists 16 candidate ORFs vs 14 P-anchored array-bearing ORFs in the report (2 non-P-anchored 3-unit candidates excluded), and 4/7 final repeat arrays match the early strict CT[GC]A list verbatim; boundary re-alignment explains this but the full selection history cannot be reconstructed (§2.6.5; `docs/phase1-audit-2026-12-28.md` addendum).")
A("11. No wet-lab experiments; not peer reviewed; **v1.1.0 local revision** of the public preprint v1.0.0 (Version DOI [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857); Concept DOI [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856)); not pushed, no new Release/tag/Zenodo record/DOI. AF3 output coordinates are not redistributed.")
A("")

# ------------------------------------------------------------------ 6 Reproducibility
A("## 6. Reproducibility and file map")
A("")
A("```bash")
A("cd publish/conj135-helitron-15aa-audit")
A("python3 scripts/01_analyze_af3_15models.py --af3-root ../../research/conjecture-135")
A("python3 scripts/02_make_fig1_code_matrix.py")
A("python3 scripts/03_make_fig2_apo_vs_dna.py")
A("python3 scripts/04_make_fig3_clash_ranking_pos4_slip.py")
A("CONJ135_UPDATE_TS=\"2026-12-28 22:00 KST\" python3 scripts/05_write_manuscript_md.py")
A("CONJ135_UPDATE_TS=\"2026-12-28 22:00 KST\" python3 scripts/06_build_ko_pdf.py")
A("python3 scripts/07_verify_package.py --write-manifest")
A("```")
A("")
A("| Path | Content |")
A("| --- | --- |")
A("| `results/verified_numbers.json` | all per-model values, ranges, comparisons, delta-vs-apo, clash analysis, ranking inversion, contact-slip map, base pairing, Phase-1 recheck |")
A("| `results/independent_audit_v1_1_0.json` | v1.1.0 independent statistical audit numbers (family coordinates, dedup 24/24, n_eff, Thr7 audit, chance models, controls, B. piniaria, reconciliation; raw `data/phase1/` unchanged) |")
A("| `results/af3_15model_table.csv` | 15-model table |")
A("| `results/pos4_contact_slip_map.csv` | 50-row pos4 nearest-base/contact table |")
A("| `results/per_residue_plddt_min_dist.csv` | 75-residue pLDDT / min-distance profile |")
A("| `results/sha256_manifest.txt` | SHA-256 manifest of every package file (except .git and the manifest) |")
A("| `inputs/` | 3 executed AF3 JSONs + metadata + FASTA; `inputs/not_executed/` 3 unexecuted JSONs; `inputs/EXECUTION_STATUS.json` |")
A("| `data/phase1/` | Phase-1 machine-readable snapshots (families, scan hits, validation, prior audit, template circularity, summary) |")
A("| `docs/phase1-audit-2026-12-28.md` | Phase-1 audit report + v1.1.0 addendum (16 vs 14 ORF; 4/7 CT-repeat reconciliation) |")
A("| `figures/` | 3 figures, 300 dpi PNG + PDF |")
A("| `scripts/` | 7 reproduction/verification scripts + README |")
A("")

# ------------------------------------------------------------------ 7 References
A("## 7. References")
A("")
A("1. Anthropic — *Claude Conjectures — Conjecture #135: Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code*, Version 2, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/135> (content_sha256 `9bfca3e5d8f76bd7e9775f4d219f36831129a93ce93dbd75be4f350d96c69c95`).")
A("2. Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162).")
A("3. Gilboda (@gilboda1), Ph.D. — *#135 곤충 Helitron 15-aa 반복 단위 코드 — 1단계 정밀 해부 (Phase 1 Audit)*, 2026-12-28, `docs/phase1-audit-2026-12-28.md`.")
A("4. Abramson, J. et al. — *Accurate structure prediction of biomolecular interactions with AlphaFold 3*, Nature 630, 493–500 (2024).")
A("5. Google DeepMind — AlphaFold Server Output Terms of Use, `terms_of_use.md`, <https://alphafoldserver.com/output-terms>.")
A("6. Grabundzija, I. et al. — *A Helitron transposon reconstructed from bats reveals a novel mechanism of genome shuffling in eukaryotes*, Nat. Commun. 7, 10716 (2016) (Helraiser; PDB 7LCC).")
A("7. Yu, B. et al. — *Structural basis of DNA recognition by the FMBP-1 STPR domain*, Nucleic Acids Res. (2016) (PDB 5D23, 5D2Q, 5D2S).")
A("8. NCBI Datasets — *Erebia disa* assembly GCA_964271725.1; *Bupalus piniaria* assembly GCA_977969895.1.")
A("9. Pfam — PF14214 `Helitron_like_N` (Pfam 36.0, HMM `Helitron_like_N.hmm`).")
A("")

# ------------------------------------------------------------------ Appendix A
A("## Appendix A. Per-model table (15 models)")
A("")
A("| Cond | m | seed | pTM | ipTM | rank | has_clash | Cα pLDDT | all pLDDT | AA_PAE med | A–B ipTM | A–C ipTM | PAE A→B med/min | PAE A→C med/min | DNA pLDDT | <4 Å | <2 Å | min dist | contacts repeat/flank | canonical pos4 | polarity |")
A("| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | --- | :-: | --- |")
for r in M:
    def g(k, fmt="{:.2f}"):
        v = r.get(k)
        return "—" if v is None else fmt.format(v)
    A(f"| {r['short']} | {r['model']} | {r['seed']} | {r['ptm']:.2f} | {g('iptm')} | {r['ranking_score']:.2f} | {r['has_clash']:.1f} | "
      f"{r['plddt_protein_CA']:.2f} | {r['plddt_protein_all']:.2f} | {r['pae_median_AA']:.1f} | {g('pair_iptm_A_B')} | {g('pair_iptm_A_C')} | "
      f"{g('pae_median_A_to_B', '{:.1f}')}/{g('pae_min_A_to_B', '{:.1f}')} | {g('pae_median_A_to_C', '{:.1f}')}/{g('pae_min_A_to_C', '{:.1f}')} | "
      f"{g('plddt_dna_all')} | {g('contacts_lt4', '{:.0f}')} | {g('contacts_lt2', '{:.0f}')} | {g('min_prot_dna_dist')} | "
      f"{g('n_contact_top_repeat', '{:.0f}')}/{g('n_contact_top_flank', '{:.0f}')} | {g('n_pos4_canonical_contact', '{:.0f}')} | "
      f"{(r['pos4_polarity'] or '—').split('_')[0]} |")
A("")
A("## Appendix B. Phase-1 33/33 matrix — per-position cells")
A("")
A("| Family | Repeat 1 | Repeat 2 | Repeat 3 | Repeat 4 | Repeat 5 |")
A("| --- | :-: | :-: | :-: | :-: | :-: |")
for f in P1["families"]:
    cells = []
    for c in f["cells"]:
        cells.append(f"{c['pos4']}{c['unit_index_from_nterm']}→{c['predicted_3rd_base']} (obs {c['observed_3rd_base']}) {'✓' if c['match'] else '✗'}")
    while len(cells) < 5:
        cells.append("—")
    A(f"| {f['id']} | " + " | ".join(cells) + " |")
A("")
A("## Appendix C. Phase-1 primary facts and file provenance")
A("")
A("- Page JSON: `raw` snapshot `page_135_live.json` (32,442 B, md5 `aa9b6d8a6156b13241329357cf8f87b9`), v2, status conjecture, released 2026-12-17T16:20:17Z, content_sha256 `9bfca3e5…c69c95`.")
A("- Genome scanned: GCA_964271725.1 (*E. disa*, 584,058,884 bp, 46 sequences, 330,957 ORFs ≥100 aa, 81 PF14214 hits, **14 P-anchored array-bearing ORFs** = 16 raw candidates in `array_loci_analysis.json` − 2 non-P-anchored 3-unit candidates, §2.6.5); secondary GCA_977969895.1 (*B. piniaria*, 385,375 ORFs, 45 hits, 18 array-bearing ORFs; matching unconfirmed: representative 7/10 is a palindrome, 5-ORF aggregate 17/33 vs 26/33 unconditional G, conditional p = 0.4107).")
A("- Phase-1 snapshots in `data/phase1/`: `summary.json`, `GCA_964271725.1_representative_families.json`, `GCA_964271725.1_array_loci_analysis.json`, `GCA_964271725.1_helitron_like_N_hits.json`, `GCA_977969895.1_array_families.json`, `GCA_977969895.1_helitron_like_N_hits.json`, `inputs_validation.json`, `prior_audit_summary.json`.")
A("- All AF3 numbers in this manuscript are recomputed from local files by `scripts/01_analyze_af3_15models.py` (v1.0.0 build artifacts frozen; see `results/verified_numbers.json` and `results/sha256_manifest.txt`); the 2026-12-28 independent audit numbers are recorded in `results/independent_audit_v1_1_0.json` and were re-derived where structural (dedup 24/24, Thr7 0, reverse/shift controls 15/33, 11/33, 11/33, 16 vs 14, 4/7).")
A("")
A(f"*Updated: {UPDATE_TS} · 업데이트: {UPDATE_TS} · Version 1.1.0 · local revision of v1.0.0 published preprint (v1.0.0 Version DOI 10.5281/zenodo.25711857; Concept DOI 10.5281/zenodo.25711856; no new DOI) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561*")
A("")

open(OUT, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("wrote", OUT, os.path.getsize(OUT), "bytes,", len(L), "lines")
