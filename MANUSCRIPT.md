# Independent computational audit of Claude Conjecture #135 — Insect Helitron 15-aa repeat code (*Erebia disa*): a three-condition, 15-model AlphaFold 3 template-free test of native vs G/C-exchanged 5′ repeat dsDNA against an apo baseline, with a Boltz-2 cross-engine sensitivity analysis (v1.2.0)

**Updated:** 2026-12-29 10:00 KST · **업데이트: 2026-12-29 10:00 KST** · **Version 1.2.0 — local revision (not pushed; no new Release/tag/Zenodo record) of the v1.0.0 preprint** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**

**Version history — 업데이트 이력:** v1.0.0 (2026-12-28 18:20 KST; public preprint, Version DOI 10.5281/zenodo.25711857) → v1.1.0 (2026-12-28 22:00 KST; local revision — 2026-12-28 independent statistical audit) → **v1.2.0 (업데이트: 2026-12-29 10:00 KST; local revision — Cross-engine sensitivity analysis: Boltz-2 Scientific 5 vs 5)**. All versions are local-only after v1.0.0; no push, Release, tag, Zenodo record or DOI change.

**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)

**DOI (v1.0.0 record):** [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856); Zenodo record <https://zenodo.org/records/25711857>). This v1.2.0 is a local revision and has no new DOI.

**Status:** v1.2.0 local revision of the public preprint — GitHub [jacobach5025-blip/conj135-helitron-15aa-audit](https://github.com/jacobach5025-blip/conj135-helitron-15aa-audit), v1.0.0 Release (id 500604461); Zenodo record [25711857](https://zenodo.org/records/25711857) (v1.0.0). v1.1.0 applied the 2026-12-28 independent statistical audit and a peer-review Major Revision terminology/statistics standard; **v1.2.0 adds the supplementary section `Cross-engine sensitivity analysis` (Boltz-2 Scientific, 5 vs 5 models)** applying the 2026-12-29 independent audit (conditional GO; supplementary-material level only). Neither revision is pushed and neither creates a new Release, tag, Zenodo record or DOI. The numeric AF3 build artifacts (`results/verified_numbers.json`, CSV files, figures 1–3) and `data/phase1/` snapshots are unchanged from v1.0.0; the v1.1.0 audit numbers are in `results/independent_audit_v1_1_0.json`; the v1.2.0 Boltz-2 numbers are in `results/boltz2_sensitivity_v1_2_0.json` and `.csv` (recomputed from the lightweight raw outputs in `data/boltz2/`).

**Companion methodology preprint:** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162).

**Audit notice:** `NOTICE.md` · **Korean PDF:** `MANUSCRIPT_KO.pdf` · **Machine-readable numbers:** `results/verified_numbers.json` (v1.0.0 AF3 build, frozen) · `results/independent_audit_v1_1_0.json` (v1.1.0 audit) · `results/boltz2_sensitivity_v1_2_0.json` + `.csv` (v1.2.0 Boltz-2 cross-engine sensitivity analysis) · **Figures:** `figures/fig1_code_matrix_33of33.{png,pdf}`, `figures/fig2_apo_vs_dna_15models.{png,pdf}`, `figures/fig3_clash_ranking_pos4_slip.{png,pdf}`, `figures/fig_boltz2_sensitivity.{png,pdf}` (v1.2.0)

> AlphaFold Server Output Terms of Use apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed. Boltz-2 outputs in `data/boltz2/` are predictions of the Boltz-2 model (boltz-community 2.10.12, MIT-licensed code); the packaged files are reduced to confidence/PAE/pLDDT matrices and gzipped PDB coordinates (MSA files, logs and processed caches are not redistributed).

---

## Abstract

**Single-seed pseudo-replication statement (v1.1.0, top of abstract).** Each AF3 condition is a single seed (5 diffusion samples = effectively *n* = 1 per condition; condition and seed effects are not separable). Therefore all `5/5`, `15/15` and `0/31` counts below are **exploratory descriptive separation** only, not confirmatory statistical inference.

**Background.** Claude Conjecture #135 proposes that some insect Helitron transposases read the 5′ end of their transposon through a modular code: 15-aa protein units, whose fourth residue is His or Asn, paired to 4-bp DNA repeats whose third base is G or C (His → G, Asn → C; an Asn followed by Thr at unit position 7 is counted as G). We performed an independent computational audit: a Phase-1 re-verification of the public record from genome sequence, followed by a Phase-2 AlphaFold Server v3 (AF3) test of the 75-aa repeat array of *Erebia disa* (FamA_1) against its own 5′ repeat dsDNA.

**Phase 1.** In *E. disa* GCA_964271725.1 (584.06 Mb, no annotation), a 6-frame ORF scan (330,957 ORFs ≥100 aa) and a Pfam PF14214 (*Helitron_like_N*) hmmsearch yielded 81 hits and 14 P-anchored array-bearing ORFs (16 raw candidates minus 2 non-P-anchored 3-unit candidates; §2.6.5). In five families and seven loci, the paired 5′ 4-bp repeat array was recovered in the same coordinate frame, and the rule (last unit aligned to first repeat) matched **33/33 positions (100%)** — the representative FamA_1 array 5 units (`PQSNRKAVQQYTAAH` … `PQVHRECVSRYSKTH`, pos4 N,H,N,H,H) against `CTGACTGACTCACTGACTCA` (third bases G,G,C,G,C). After removing 9 duplicate positions (27.3%) from identical A and B copies, the code is **24/24 positions across 5 families**. The printed consensus core `VKKYQQKH` was absent verbatim (relaxed 6-frame regex: *E. disa* 35 / *Bupalus piniaria* 31 hits, none scoring ≥9/15; *B. piniaria* repeat matching only partial, 7/10, flagged unconfirmed). No prior independent audit was found in the searched public indexes (0 teams; scoped statement, not a priority claim). No template circularity: *E. disa* has 0 UniProt entries and no AFDB model; the only PDB Helitron transposase structure (7LCC) lacks the N-terminal 1–109 region, and STPR/FMBP-1 structures (5D23/5D2Q/5D2S) are 23-aa shape-readout repeats with no sequence homology. **Independent statistical audit (2026-12-28):** effective sample size n_eff spans 21.35 / 7.51 / 4.56 / 1.56–2.34 under increasing correlation assumptions (actual independent-event count not fixed); the Thr7 exception is applied 0 times (E. disa 33 units; B. piniaria 115 units) and is unverified; G/C-fixed post-hoc adjusted p is 0.000025 (base rule) to 0.002000 (bidirectional + global common shift); chance of complete match ranges from 1/40,000 (dedup + G/C fixed) to **1/4 (p = 0.25)** under length- and G-count-matched full-array swaps, so **coinheritance cannot be excluded (insufficient statistical power)**; *B. piniaria* cross-species reproduction is unconfirmed (representative `CCGGGGGGCC` is a palindrome: 7/10 both directions, circular-shift max 9/10, G/C-fixed p = 0.2619, circular-shift p = 0.3000; 5 same-length-deduplicated ORFs aggregate 17/33 proposed < 19/33 reverse < 26/33 unconditional G, conditional p = 0.4107; original long-read 14/17 is a separate dataset).

**Phase 2 (3 conditions × 5 models = 15 template-free AF3 models; 1 seed per condition; single-seed pseudo-replicates, exploratory descriptive separation only).** (1) **DNA-associated change in predicted structure:** the protein Cα pLDDT rose from apo 64.72–65.36 to 72.41–74.52 (native dsDNA, Δ +8.44) and 74.14–75.25 (G/C-exchanged dsDNA, Δ +9.72); the within-protein PAE median fell from 19.6–21.4 Å to 6.9–7.2 Å and 6.9–7.3 Å (Δ -13.64 / -13.56 Å); pTM rose from 0.25–0.27 to 0.31–0.32 / 0.31–0.32. In exploratory descriptive terms, all four confidence metrics show sample-level separation of both DNA conditions from apo (5-vs-5; exact permutation probability 1/252 only if the 5 models were exchangeable). (2) **No base-specific readout detected:** native and G/C-exchanged DNA are indistinguishable — chain-pair ipTM A–B/A–C 0.06–0.08 vs 0.07–0.08; PAE A→B median 26.6–28.4 vs 26.4–28.0 Å; **0 of 31 compared metrics shows complete 5-vs-5 separation (exploratory descriptive)**, and the G/C-exchanged condition even has the slightly higher mean pLDDT (Cα 74.82 vs 73.55; native higher in 2/25 cross pairs). In the pos4 contact-slip map, the canonical code register (residue 4 ↔ top 29, 19 ↔ 25, 34 ↔ 21, 49 ↔ 17, 64 ↔ 13) is reproduced by 0/10 DNA models; only 2/50 residue–model pairs contact the canonical third-base position (<4 Å), and only 1/50 match the code on the top-strand base. (3) **Global clash flag below threshold with local overlaps:** all 15/15 models report `has_clash = 0.0` (AF3 global clash criterion: >50% of a chain or >100 clashing atoms), yet all 10/10 DNA models have protein–DNA heavy-atom pairs <2.0 Å (143 pairs; 53 <1.5 Å; minimum 0.38 Å; native 2–54 pairs, G/C-exchanged 2–10) — local overlaps below the global clash-flag threshold. (4) **`ranking_score` inversion (ranking–interface-metric mismatch):** the DNA-free apo model m0 scores 0.45, higher than every DNA complex (native max 0.40; G/C-exchanged max 0.37); under the official AF3 formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` this is an expected ranking–interface-metric mismatch, not an algorithm defect.

**Cross-engine sensitivity analysis (v1.2.0, supplementary — Boltz-2 Scientific, 5 vs 5; exploratory descriptive, no inferential p-values).** The same three-sequence system (75-aa FamA_1 array + 40-bp native or G/C-exchanged dsDNA) was run on a second engine, Boltz-2 (boltz-community 2.10.12; Colab Tesla T4; Boltz-2 Scientific preset: `diffusion_samples=5`, `recycling_steps=5`, `use_potentials=True`, `step_scale=1.638` [default 1.5]; `--seed` not set; `--use_msa_server` returned a **query-only single-sequence MSA**; one run per DNA sequence). Models m0–m4 are ordered by `confidence_score` (confidence ranks, not paired replicates). With the `pair_chains_iptm` / `pair_chains_pae` index direction verified against the raw arrays and the v2.10.12 source, the **strand-averaged pair-ipTM** (mean of `pair_chains_iptm[0][1]` and `[0][2]`) had median **0.594** (native; 0.521–0.835) vs **0.803** (G/C-exchanged; 0.765–0.841), and **mean PAE** over the two A-row PAE blocks had median **14.29** vs **7.38 Å**. Two **PAE-minimum definitions are kept separate**: ① mean of the two strand-wise minima, median **7.205** vs **3.155 Å**; ② global minimum over the two A-row blocks, median **7.09** vs **3.06 Å**. Nested threshold counts on the 3-dp strand-averaged pair-ipTM: ≥0.75 **2/5 vs 5/5**; ≥0.80 **2/5 vs 3/5**; ≥0.82 **2/5 vs 1/5** (ordering reversed; with the unrounded native m0 value 0.81986 the ≥0.82 count is 1/5 vs 1/5 — a tie). The score distributions overlapped (two native samples reached the G/C-exchanged range). Protein–DNA heavy-atom contacts **<2.0 Å: 0/10 models, 0 pairs** (minimum **2.40–2.44 Å**) vs AF3 10/10 models, 143 pairs (min 0.38 Å) — **not a pure accuracy comparison, because Boltz-2 ran with `use_potentials=True` and AF3 did not**. On the same definitions the AF3 comparison values are: strand-averaged pair-ipTM median 0.070 vs 0.070; mean PAE 25.37 vs 25.94 Å; PAE min ① 13.40 vs 13.70 Å, ② 13.2 vs 13.6 Å; Cα pLDDT median 73.91 vs 74.89 (Boltz-2: 41.1 vs 44.4 — the pLDDT gap coincides with the query-only MSA, but AF3's internal MSA depth is not verified, so it is not attributed to MSA depth alone). *“In one query-only Boltz-2 run per DNA sequence, the G/C-exchanged construct showed a higher median strand-averaged pair-ipTM (0.803 vs 0.594) and lower median mean PAE (7.38 vs 14.29 Å) than the native construct. The score distributions overlapped, with two native samples achieving comparably high interface confidence. These observations do not establish differential binding affinity or base-specific recognition.”* This is an engine-choice sensitivity analysis, not an independent confirmation of structure; the two engines do not give the same interface-confidence outcome.

**Scope statement.** We do not claim that the code is disproved, that the 33/33 correlation is causal, or that binding was tested. We report what the Phase-1 sequences, the 15 AF3 models and the v1.2.0 Boltz-2 sensitivity runs actually show: the sequence-level rule is reproducible in *E. disa* (33/33; 24/24 after deduplication) but coinheritance is not excluded; AF3 shows a DNA-associated change in predicted structure of the 75-aa array irrespective of the third-base identity, with no base-specific readout or canonical register detected in this 75-aa fragment and single-seed design; the Boltz-2 run (query-only MSA, 5 diffusion samples per DNA sequence, potentials enabled, confidence-ranked models) gives higher median interface-confidence scores for the G/C-exchanged construct than for native, with overlapping score distributions — these observations do not establish differential binding affinity or base-specific recognition.

**Recommended conclusion (independent audit, kept verbatim in Korean; English rendering follows).** *E. disa에서 관찰된 완전한 서열 대응은 단순 염기 조성에 따른 무작위 기대를 크게 초과하였다. 그러나 패밀리 수준의 계통적 비독립성과 제한된 교차종 재현성으로 인해 직접적인 분자 인식 기전은 확정되지 않았다.* — ’The complete sequence correspondence observed in E. disa greatly exceeded the random expectation from simple base composition alone. However, because of phylogenetic non-independence at the family level and limited cross-species reproducibility, a direct molecular recognition mechanism is not established.’

## 1. Introduction and scope

Claude Conjecture #135 (*Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code*, Version 2, released 2026-12-17T16:20:17Z, <https://conjectures.claude.com/genome-gazing/135>, status conjecture/Open; content_sha256 `9bfca3e5…c69c95`, 32,442 B, md5 `aa9b6d8a6156b13241329357cf8f87b9`) proposes a DNA-recognition code in insect Helitrons: a 15-aa repeat unit (printed consensus `PEV[H/N]RAAVKKYQQKH`), whose fourth residue (His or Asn) matches the third base (G or C) of a 4-bp repeat at the transposon 5′ end, with the last unit aligned to the first repeat. The original post reports, among other statistics, 90 of 156 testable held-out families predicted vs 21 shuffled and 17 reversed; 52 of 79 new-assembly families; 88 of 107 species pairs varying as the rule predicts; and ESMFold2 structure modelling of 10 natural arrays with reversed and G/C-exchanged controls (results not reported).

This audit has two phases. **Phase 1** re-verifies the public record from genome sequence and checks for prior independent audits and template circularity (`docs/phase1-audit-2026-12-28.md`, machine-readable snapshots in `data/phase1/`). **Phase 2** tests the structural prediction with AlphaFold Server v3: the 75-aa unit array of the *E. disa* representative FamA_1 was modelled with its native 5′ repeat dsDNA (40 bp), with a G/C-exchanged dsDNA of identical composition and structure (third bases inverted at every repeat), and alone (apo). We did not reproduce the original author's genome-wide statistics; we test one representative locus structurally. We did not run the three additional controls that Phase 1 had prepared (reversed array, unit-swap, H↔N mutant) — they are packaged as `inputs/not_executed/` and flagged NOT EXECUTED.

**What is claimed and what is not.** Claimed: (i) the sequence-level H→G / N→C rule holds 33/33 across 7 *E. disa* loci; (ii) AF3 predicts a similar structure and confidence for both dsDNA complexes, irrespective of the third-base identity; (iii) the global `has_clash = 0.0` flag coexists with sub-2.0 Å local overlaps in 10/10 DNA models; (iv) the AF3 `ranking_score` ranks the apo model first (ranking–interface-metric mismatch). Not claimed: disproval of the code; causality of the 33/33 correlation (coinheritance is possible); base-specific binding; wet-lab binding; priority.

## 2. Phase 1 — public-record re-verification (2026-12-28)

### 2.1 Prior independent audits — 0 (scoped)

| Source | Query / scope | Result |
| --- | --- | --- |
| DataCite | 6 queries (`"Claude Conjecture 135"`, `"genome-gazing/135"`, `"Claude Conjecture #135"`, Helitron/15-residue queries) | 0 (sweep of 97 `"Claude Conjecture"` records: 0 for #135/Helitron) |
| Zenodo API | `"Claude Conjecture 135"` | 0 |
| GitHub repositories | 127 `claude conjecture` repos + 9 `genome-gazing` repos | 0 for #135; issues 0; code search HTTP 401 (unauthenticated, unverified) |
| Europe PMC | 3 queries | 0 audits (1 review PPR1400184, not an audit) |
| Crossref | query | 0 audits (top results = Helraiser/7LCC background only) |
| OpenAlex | q1 HTTP 200 total 0; q2–q4 HTTP 429 | 0 / 429 recorded only |
| Web search | 2 queries | 0 audit hits (grant mirror, LessWrong Elo mention only) |

Verdict: prior dedicated audits = 0 within the searched public indexes (checked 2026-12-28 16:20-16:45 KST); this is a scoped index statement, not a priority claim.

### 2.2 Sequence recovery — *E. disa* GCA_964271725.1

| Step | Result |
| --- | ---: |
| Genome | *Erebia disa* GCA_964271725.1, 584.06 Mb, 46 sequences, no annotation |
| 6-frame ORFs ≥100 aa | 330,957 |
| Pfam PF14214 (`Helitron_like_N`) hmmsearch hits (E ≤ 1e-3) | 81 |
| 15-aa period-15 array-bearing ORFs (P-anchored; 16 raw candidates − 2 non-P-anchored 3-unit; §2.6.5) | 14 |
| After duplicate removal (identical A and B copies) | 24/24 positions (5 families) |
| Loci with a matched 5′ 4-bp repeat array (5 families) | 7 |
| Matched unit ↔ repeat positions | 33/33 (100%) |

The printed consensus core `VKKYQQKH` (`PEV[H/N]RAAVKKYQQKH`) does not occur verbatim in *E. disa* or *B. piniaria*: a codon-degenerate regex search gave 0 hits, and a relaxed 6-frame regex (`[VILM][RK][RK][YF][QE][QE][RK][HKRN]`) gave 35 (*E. disa*) and 31 (*B. piniaria*) random-level hits, none scoring ≥9/15. *E. disa* units are divergent (e.g., `PQSNRKAVQQYTAAH`, `PQVHQEAVQRYTVTH`). *B. piniaria* (GCA_977969895.1; 385,375 ORFs, 45 PF14214 hits, 18 array-bearing ORFs) has units closer to the printed consensus (`PEVHRESVKKYTSSK`, `PQVNRDAVKKYRSNK`, `PEVNRAAVKKYTSSK` …), but repeat-array matching was only partial in this pass (representative 7/10) and is reported as unconfirmed (`[미확인]`).

### 2.3 The 33/33 H→G / N→C code matrix

Rule: the last 15-aa unit is aligned to the first 4-bp repeat; His → G, Asn → C; an Asn with Thr at unit position 7 is counted as G (this exception is applied 0 times in the 33 units and 115 B. piniaria units; §2.6.2). Table 1 lists all seven loci, re-derived from `data/phase1/GCA_964271725.1_representative_families.json` by `scripts/01_analyze_af3_15models.py`. After deduplication of identical copies (9 positions; 27.3%) the same rule gives **24/24 across 5 families**.

**Table 1.** Phase-1 code matrix — 5 *E. disa* families / 7 loci, 33 unit↔repeat positions, 33/33 matched.

| Family | ORF (chrom\|strand\|frame\|aa0\|aa1) | ORF aa | Units | pos4 (N→C) | Predicted 3′ (5′→3′) | Observed 3′ (5′→3′) | Match | Array (+ genomic coords) |
| --- | --- | ---: | ---: | --- | --- | --- | :-: | --- |
| **FamA_1** | `OZ186320.1|-|2|5650704|5651738` | 1034 | 5 | NHNHH | **GGCGC** | **GGCGC** | **5/5** | `CTGACTGACTCACTGACTCA` (2201111–2201131) |
| **FamA_2** | `OZ186303.1|-|2|719625|721488` | 1863 | 5 | NHNHH | **GGCGC** | **GGCGC** | **5/5** | `CTGACTGACTCACTGACTCA` (23564798–23564818) |
| **FamC** | `OZ186311.1|-|1|3661879|3663341` | 1462 | 5 | NNHNH | **GCGCC** | **GCGCC** | **5/5** | `CTGATTCACTGACTCACTCA` (11045368–11045388) |
| **FamB_1** | `OZ186301.1|+|0|4220855|4222322` | 1467 | 4 | HNHH | **GGCG** | **GGCG** | **4/4** | `CTGACTGACTCACTGA` (12658939–12658955) |
| **FamB_2** | `OZ186306.1|-|1|3435279|3437126` | 1847 | 4 | HNHH | **GGCG** | **GGCG** | **4/4** | `CTGACTGACTCACTGA` (13988150–13988166) |
| **FamG** | `OZ186304.1|+|0|3264051|3265924` | 1873 | 5 | NHNNH | **GCCGC** | **GCCGC** | **5/5** | `CTGATTCACTCACTGACTCA` (9789822–9789842) |
| **FamF** | `OZ186325.1|-|2|2599301|2601329` | 2028 | 5 | HHHNN | **CCGGG** | **CCGGG** | **5/5** | `GTCACTCACTGACTGACTGA` (5945244–5945264) |
| **Total** | | | **33** | | | | **33/33 (100%)** | 7 loci / 5 families |

Representative FamA_1 (AF3 input; ORF `OZ186320.1|-|2|5650704|5651738`, 1034 aa; array aa 428–502; 5′ array at genomic + strand 2,201,111–2,201,131):

- Protein 75 aa: `PQSNRKAVQQYTAAHPQVHQEAVQRYTVTHPQVNQEAVQRYTAAHPEIHRQAAFRYQHMHPQVHRECVSRYSKTH`
- Units (N→C): U1 `PQSNRKAVQQYTAAH` · U2 `PQVHQEAVQRYTVTH` · U3 `PQVNQEAVQRYTAAH` · U4 `PEIHRQAAFRYQHMH` · U5 `PQVHRECVSRYSKTH`
- Repeat array (5′→3′ top strand): 5′ flank `GCTGCTCGTG` + `CTGACTGACTCACTGACTCA` + 3′ flank `TTGATCACCT`; third bases at top positions 13, 17, 21, 25, 29 = **GGCGC**.
- G/C-exchanged repeat array: `CTCACTCACTGACTCACTGA` (third bases **CCGCG**); identical composition, flanks and duplex length.

**Self-refutation of Phase 1.** (i) The sample is one species (*E. disa*, with *B. piniaria* only partial); the original genome-wide statistics (90/156 etc.) were not recomputed. (ii) Only complete intact ORFs were used, without exon-less/exon-bearing distinction. (iii) A match was counted only where repeat number = unit number (the original also allows repeat = unit + 1). (iv) A 33/33 match has a naive chance of 2⁻³³, but repeat array and units could be coinherited in the same lineage — the correlation is not evidence of protein–DNA recognition (the original post states the same limitation).

### 2.4 Template circularity — none

| Item | Status |
| --- | --- |
| UniProt *E. disa* (taxon 1664817) | **0 entries** → no AFDB model for these sequences |
| PDB 'Helitron transposase' | **1 entry: 7LCC** (bat Helraiser + LTS, cryo-EM 3.66 Å); modelled residues **110–1495**, N-terminal **1–109 unresolved** (STPR-like region) |
| STPR / FMBP-1 precedents | **5D23** (1.95 Å, 13-bp DNA), **5D2Q** (2.40 Å, 20-bp DNA), **5D2S** (2.20 Å, 18-bp DNA): 23-aa repeats (2-aa linker + 21-aa helix), 4 bp per repeat, mainly **shape** readout along the major groove; no sequence homology to 15-aa units |
| Verdict | No template circularity (AF3 `useStructureTemplate: false`; 0 `templates/` dirs; 0 `_ma_template` rows in 15/15 mmCIF) |

Caution from the STPR precedent: an all-alpha repeat array can sit on dsDNA by shape alone, independent of base identity. For this reason a G/C-exchanged DNA control (identical composition, third bases inverted) was included alongside the native complex and an apo baseline.

### 2.5 AF3 input design (6 inputs; 3 executed)

All inputs: `dialect: alphafoldserver`, `version: 3`, top-level 1-element list, single string `modelSeeds`, all `proteinChain.useStructureTemplate: false`, DNA top/bottom chains reverse complements, name/file stem `[A-Za-z0-9_]+`. 40-nt top strand = 10-nt 5′ flank `GCTGCTCGTG` + 20-nt repeat array + 10-nt 3′ flank `TTGATCACCT`; bottom = reverse complement. **`useStructureTemplate: false` denotes template blocking at inference time: MSA and learned memory are retained** (this is not a parametric-memory-free prediction).

| Key | Seed | File | Protein + DNA → tokens | Design | Status |
| :-: | ---: | --- | --- | --- | --- |
| **N** | 135001 | `af3_135_native_array_native_dsDNA.json` | 75 + 40 + 40 → **155** | FamA_1 array + native dsDNA (third bases GGCGC = code) | **EXECUTED** (`af3_native_native/`) |
| **G** | 135002 | `af3_135_native_array_GCexchanged_dsDNA.json` | 75 + 40 + 40 → **155** | FamA_1 array + G/C-exchanged dsDNA (third bases CCGCG ≠ code) | **EXECUTED** (`af3_native_GCexchanged/`) |
| **A** | 135006 | `af3_135_native_array_apo.json` | 75 → **75** | FamA_1 array alone | **EXECUTED** (`af3_native_apo/`) |
| — | 135003 | `inputs/not_executed/af3_135_reversed_array_native_dsDNA.json` | 155 | array reversed (U5→U1) + native dsDNA | NOT EXECUTED |
| — | 135004 | `inputs/not_executed/af3_135_unitswap_array_native_dsDNA.json` | 155 | unit-swap [U2,U1,U4,U3,U5] + native dsDNA | NOT EXECUTED |
| — | 135005 | `inputs/not_executed/af3_135_HNmutant_array_native_dsDNA.json` | 155 | H↔N mutant array (pos4 H,N,H,N,N) + native dsDNA | NOT EXECUTED |

Phase-1 input validation: 6/6 files valid, 0 errors (`data/phase1/inputs_validation.json`). The three unexecuted inputs are included (flagged) for reproducibility but contribute no models to this audit.

### 2.6 Independent statistical audit (2026-12-28) — ancestry, overfitting, chance and reproducibility

An independent statistical and reproducibility audit of the v1.0.0 GitHub JSON snapshots (6 files, SHA-256 checked) recomputed the Phase-1 claims; the numbers are recorded in `results/independent_audit_v1_1_0.json`. The raw snapshots in `data/phase1/` are unchanged (no tampering).

#### 2.6.1 Common ancestry, duplicate removal and effective sample size

**Table 7.** Family coordinates and code patterns (amino-acid positions 4 and 7 excluded from family similarity).

| Family | Coordinates | Observed pattern | Identical copies |
| --- | ---: | --- | --- |
| **A** | 2 | `GGCGC` | yes — FamA_1 and FamA_2 have identical protein and DNA arrays |
| **B** | 2 | `GGCG` | yes — FamB_1 and FamB_2 have identical protein and DNA arrays |
| **C** | 1 | `GCGCC` | — |
| **G** | 1 | `GCCGC` | — |
| **F** | 1 | `CCGGG` | — |

- **5 families, 7 loci.** Original observation 33/33; duplicate copies add 9 positions (27.3%; A 5 + B 4); after deduplication **24/24 positions across 5 families**. Both counts are reported side by side.
- **Effective sample size sensitivity (`n_eff`)**: identical copies only with complete correlation **21.35**; within-family additional correlation 0.5 **7.51**; family treated as one event **4.56**; common evolutionary-branch model **1.56–2.34** (two distance metrics, sensitivity analysis). The actual number of phylogenetically independent events cannot be fixed from the current data.

#### 2.6.2 Thr7 exception rule (Asn→G) and overfitting audit

- **Application cases: 0 in *E. disa* 33 units; 0 in *B. piniaria* 115 units.** Removing the Asn+Thr7→G exception keeps 33/33 unchanged; the exception rule itself is **unverified** (pre-specified in the original post but never applied).
- Post-hoc search adjusted *p*, conditional on the per-family G/C count: base rule **0.000025**; Thr7 exception selection **0.000025**; other 14 positions × 20 residues exception **0.000025**; all binary mapping tables **0.000075**; bidirectional alignment **0.000150**; bidirectional + global common shift **0.002000**.
- The base H/N rule has a strong order correspondence, but the Thr7 exception is unverified; genome-wide candidate-selection and boundary-search corrections cannot be computed from public data alone.

#### 2.6.3 Exact chance probabilities and failure to exclude coinheritance

**Table 8.** Null models and probability of complete match.

| Null model | Probability of complete match |
| --- | ---: |
| Independent 33 binary trials | 1/8,589,934,592 |
| G/C ratio fixed per 7 coordinates | 1/1,600,000 |
| Deduplication + G/C ratio fixed | 1/40,000 |
| 4-bp motif background fixed | 1/5,760 |
| Per-family independent circular shift | 1/2,500 |
| Common circular shift across all families | 1/20 |
| Length-based family full-array swap | 1/24 |
| Length- and G-count-matched full-array swap (A↔F, C↔G, B fixed: only 4 assignments) | **1/4 (p = 0.25)** |

**Direction and shift controls:** original direction **33/33 (24/24 dedup)**; reverse **15/33 (10/24)**; left shift by 1 nt **11/33 (8/24)**; right shift by 1 nt **11/33 (8/24)**.

**Verdict:** the simple G/C chance explanation is conditionally rejected and position-specific order correspondence is strong, but **excluding coinheritance fails (p = 0.25; insufficient statistical power)**.

#### 2.6.4 *B. piniaria* cross-species reproducibility — unconfirmed

- Representative 7/10: predicted `CCGGGGGGCC` is a **palindrome** → reverse also 7/10; best circular shift **9/10**; G/C-fixed exact test **p = 0.2619**; circular-shift test **p = 0.3000**.
- Across the 18 ORFs in the repository, removing same-length duplicates leaves **5 ORFs** (33 positions): proposed code **17/33** < reverse **19/33** < unconditional G prediction **26/33** (composition-based random expectation 15.5/33; aggregate conditional **p = 0.4107**).
- The separate *B. piniaria* long-read result reported by the original hypothesis (**14/17**) is a distinct dataset and is kept separate from this assembly-based analysis.

#### 2.6.5 Internal reproducibility noise — reconciliation (16 vs 14 ORFs; 4/7)

- `data/phase1/GCA_964271725.1_array_loci_analysis.json` (early 08 scan) lists **16** candidate array-bearing ORFs. Two (`OZ186311.1|+|2|2479737|2481458`, `OZ186327.1|+|1|2025496|2027419`) are 3-unit non-P-anchored candidates (`TSIGGNPISRYGIPE…`); removing them gives the report's **14 P-anchored** array-bearing ORFs (= 7 final loci + 7 unconfirmed arrays).
- The early strict CT[GC]A repeat list matches the final full repeat array in **4/7** loci (FamA_1, FamA_2, FamB_1, FamB_2); FamC, FamG and FamF contain TTCA/GTCA and were captured only by the final P-anchored array extraction.
- All **7/7** final unit cuts differ from the early offset-based cuts (phase +5 aa for A/B, +7 aa for G, −5 aa for F; FamC truncated at 4 units). Boundary re-alignment and repeat-definition change explain the differences, but the full selection history cannot be reconstructed, so the magnitude of selection bias is **undetermined**.
- Raw JSON snapshots were not altered; the detailed reconciliation is in the v1.1.0 addendum to `docs/phase1-audit-2026-12-28.md`.

#### 2.6.6 Recommended conclusion (kept verbatim)

> E. disa에서 관찰된 완전한 서열 대응은 단순 염기 조성에 따른 무작위 기대를 크게 초과하였다. 그러나 패밀리 수준의 계통적 비독립성과 제한된 교차종 재현성으로 인해 직접적인 분자 인식 기전은 확정되지 않았다.

*English rendering:* The complete sequence correspondence observed in *E. disa* greatly exceeded the random expectation from simple base composition alone. However, because of phylogenetic non-independence at the family level and limited cross-species reproducibility, a direct molecular recognition mechanism is not established.

## 3. Phase 2 — AF3 3 conditions × 5 models = 15 models (all template-free)

### 3.1 Chain verification and template-free status

Every model was verified from its output mmCIF and full-data JSON (not assumed from the input order): **chain A** CA sequence = the 75-aa FamA_1 array; **chain B** P-sequence = the 40-nt DNA top strand; **chain C** P-sequence = the 40-nt bottom strand (DNA jobs); token counts A=75, B=40, C=40 (DNA jobs) / A=75 (apo); atom counts A=628. Output chain order equals submitted order in all three jobs (no AF3 chain rearrangement). Template-free: 3/3 job requests `useStructureTemplate: false` — **template blocking at inference time (MSA and learned memory are retained)** — 0 `templates/` directories, **0 `_ma_template` rows in 15/15 mmCIF**, `_ma_template = 0` per model (`results/verified_numbers.json → af3_design`).

**DNA duplex integrity.** In all 10 DNA models the two DNA strands form a duplex: 40/40 Watson–Crick base pairs (B–C heavy-atom base–base distance <4.0 Å and a canonical WC H-bond atom pair <4.0 Å; mean minimum base–base distance [2.74, 2.77] Å native, [2.74, 2.78] Å G/C-exchanged), with chain-pair ipTM B–C 0.32–0.36 / 0.31–0.36 and PAE minimum B→C 1.50–1.60 / 1.50–1.80 Å.

### 3.2 DNA-associated change in predicted structure of the 75-aa array (apo → +DNA; exploratory descriptive)

**Table 2.** Per-condition ranges (5 models) and apo-relative mean differences. `pLDDT_CA` = mean Cα pLDDT over residues 1–75; `pLDDT_all` = all-atom mean; `AA_PAE median` = median of the 75 × 75 within-protein PAE block; Δ = condition mean − apo mean.

| Metric (5-model range) | **N** native dsDNA | **G** G/C-exchanged dsDNA | **A** apo | Δ vs apo (N / G) | Separation vs apo |
| --- | ---: | ---: | ---: | ---: | --- |
| **protein Cα pLDDT** | **72.41–74.52** | **74.14–75.25** | **64.72–65.36** | **+8.44 / +9.72** | descriptive 5-vs-5 |
| protein all-atom pLDDT | 67.49–69.41 | 68.99–70.02 | 60.37–60.88 | +7.82 / +8.95 | descriptive 5-vs-5 |
| **within-protein PAE median (Å)** | **6.9–7.2** | **6.9–7.3** | **19.6–21.4** | **-13.64 / -13.56** | descriptive 5-vs-5 |
| **pTM** | **0.31–0.32** | **0.31–0.32** | **0.25–0.27** | **+0.060 / +0.058** | descriptive 5-vs-5 |
| ranking_score | 0.28–0.40 | 0.30–0.37 | 0.26–0.45 | -0.004 / -0.018 | no (overlap: apo m0 = 0.45) |

Both dsDNA conditions show a **DNA-associated change in predicted structure** relative to apo in all 5 models each — an increase in predicted confidence (Cα pLDDT +8.44 / +9.72; within-protein PAE median -13.64 / -13.56 Å; pTM +0.060 / +0.058). In exploratory descriptive terms, sample-level separation (5-vs-5) is seen for pLDDT_CA, pLDDT_all, AA_PAE median and pTM; exact one-sided permutation probability 1/252 applies only under an exchangeability assumption (two-sided 2/252). Models are single-seed pseudo-replicates (one seed per condition; condition and seed effects not separable), so this is exploratory descriptive separation only, not a confirmatory significance test.

### 3.3 Native vs G/C-exchanged DNA — no base-specific readout detected (exploratory descriptive)

**Table 3.** Interface and confidence metrics (5-model ranges). None of the 31 metrics compared between native and G/C-exchanged DNA shows complete 5-vs-5 separation (`comparisons.native_vs_gcex`).

| Metric (5-model range) | **N** native dsDNA | **G** G/C-exchanged dsDNA | native > G/C in 25 cross pairs |
| --- | ---: | ---: | ---: |
| chain-pair ipTM A–B (protein–top strand) | 0.06–0.08 | 0.07–0.08 | 8/25 |
| chain-pair ipTM A–C (protein–bottom strand) | 0.06–0.08 | 0.07–0.08 | 8/25 |
| chain-pair ipTM B–C (duplex strands) | 0.32–0.36 | 0.31–0.36 | 15/25 |
| PAE min A→B (Å) | 12.6–15.4 | 12.8–14.7 | 11/25 |
| PAE median A→B (Å) | 26.6–28.4 | 26.4–28.0 | 12/25 |
| PAE min A→C (Å) | 12.6–15.7 | 12.6–15.7 | 10/25 |
| PAE median A→C (Å) | 26.7–28.3 | 26.4–27.9 | 11/25 |
| protein Cα pLDDT | 72.41–74.52 | 74.14–75.25 | 2/25 |
| protein all-atom pLDDT | 67.49–69.41 | 68.99–70.02 | 2/25 |
| DNA all-atom pLDDT | 50.11–52.07 | 50.61–51.99 | 12/25 |
| protein–DNA atom pairs <4.0 Å | 286–608 | 249–343 | 21/25 |
| protein–DNA atom pairs <2.0 Å | 2–54 | 2–10 | 14/25 |
| minimum protein–DNA distance (Å) | 0.38–1.35 | 1.33–1.51 | 1/25 |
| contact residues <4.0 Å | 35–44 | 34–39 | 18/25 |
| repeat-array nucleotides contacted (top positions 11–30) | 8–15 | 12–17 | 3/25 |
| pos4 residues contacting the canonical third-base position | 0–1 | 0–1 | 4/25 |

All ranges overlap. The G/C-exchanged DNA shows at least as high predicted confidence and interface metrics as the native DNA (mean Cα pLDDT 74.82 vs 73.55; native higher in only 2/25 cross pairs; contacts <4 Å mean 432.2 vs 291.2). The interface prediction confidence for the protein–DNA pair is low in both conditions (ipTM 0.06–0.08) and identical within rounding, while the DNA duplex itself is modelled with high interface prediction confidence (B–C ipTM 0.31–0.36).

### 3.4 The pos4 (His/Asn) contact-slip map

For each of the five pos4 residues (4 N, 19 H, 34 N, 49 H, 64 H) the nearest DNA base (sidechain heavy atom vs base ring atom, either strand) was mapped to top-strand coordinates. Canonical alignment by the code: residue 4 (U1) ↔ repeat 5 top 29, 19 (U2) ↔ 25, 34 (U3) ↔ 21, 49 (U4) ↔ 17, 64 (U5) ↔ 13. Full 50-row table: `results/pos4_contact_slip_map.csv` and Figure 3C.

**Table 4.** pos4 nearest-base top-strand positions per model (canonical = [29, 25, 21, 17, 13]; offsets = nearest − canonical; slope = linear fit of nearest position vs unit index, nt per unit; polarity = sign of slope relative to the top strand).

| Model | nearest top positions (res 4,19,34,49,64) | offsets vs canonical | slope | polarity | canonical contacts (<4 Å) | code match (top strand / contacted base) |
| --- | --- | --- | ---: | --- | :-: | :-: |
| native m0 | [32, 28, 26, 22, 18] | [3, 3, 5, 5, 5] | -3.40 | antiparallel | 0 | 0 / 0 |
| native m1 | [18, 22, 26, 29, 32] | [-11, -3, 5, 12, 19] | +3.50 | parallel | 0 | 0 / 0 |
| native m2 | [29, 26, 23, 21, 20] | [0, 1, 2, 4, 7] | -2.30 | antiparallel | 1 | 1 / 1 |
| native m3 | [35, 32, 30, 26, 25] | [6, 7, 9, 9, 12] | -2.60 | antiparallel | 0 | 0 / 0 |
| native m4 | [36, 32, 29, 26, 22] | [7, 7, 8, 9, 9] | -3.40 | antiparallel | 0 | 0 / 0 |
| gcex m0 | [18, 22, 26, 29, 32] | [-11, -3, 5, 12, 19] | +3.50 | parallel | 0 | 0 / 0 |
| gcex m1 | [35, 32, 30, 26, 22] | [6, 7, 9, 9, 9] | -3.20 | antiparallel | 0 | 0 / 0 |
| gcex m2 | [17, 22, 26, 29, 33] | [-12, -3, 5, 12, 20] | +3.90 | parallel | 0 | 0 / 0 |
| gcex m3 | [18, 22, 26, 29, 32] | [-11, -3, 5, 12, 19] | +3.50 | parallel | 0 | 0 / 0 |
| gcex m4 | [14, 19, 22, 25, 29] | [-15, -6, 1, 8, 16] | +3.60 | parallel | 1 | 0 / 1 |

Across the 10 DNA models and 50 pos4 residue–model pairs, only **2/50** contact the canonical third-base position (<4.0 Å; native m2 N4 at 2.92 Å and G/C-exchanged m4 N34 at 3.82 Å). The code matches the top-strand base in **1/50** (native m2 N4 only) and the contacted base in **2/50** (native m2 N4; G/C-exchanged m4 N34 via the bottom-strand C) — i.e., the single 'match' in the G/C-exchanged condition is on the opposite strand and is not a base-specific signal. The register slips by 0–20 nt relative to canonical and the polarity flips (5 models parallel / 5 antiparallel to the top strand: native 4 antiparallel + 1 parallel; G/C-exchanged 1 antiparallel + 4 parallel). No model reproduces the canonical register; the contacting base slips from residue to residue within each model.

### 3.5 Global `has_clash = 0.0` flag vs recomputed <2.0 Å local overlaps — local overlaps below the global clash-flag threshold

**Table 5.** AF3 summary flag vs recomputed protein–DNA heavy-atom overlaps per condition (linear heavy-atom pairs; apo has no DNA).

| Condition | has_clash = 0 | models with min dist <2.0 Å | models with min dist <1.5 Å | pairs <2.0 Å (sum) | pairs <1.5 Å (sum) | min distance range (Å) | pairs per model |
| --- | :-: | :-: | :-: | ---: | ---: | --- | :-: |
| native | 5/5 | 5/5 | 5/5 | 121 | 48 | 0.38–1.35 | 2–54 |
| gcex | 5/5 | 5/5 | 4/5 | 22 | 5 | 1.33–1.51 | 2–10 |
| apo | 5/5 | 0/5 | 0/5 | 0 | 0 | — | — |
| **Total** | **15/15** | **10/10 DNA** | **9/10 DNA** | **143** | **53** | **0.38** | 2–54 |

**Definition of the AF3 `has_clash` flag (global clash criterion):** a model is flagged only when a clash involves more than 50% of the residues of a chain or more than 100 clashing atoms. A value of `0.0` in all 15/15 models therefore means only that this global threshold was not crossed; it does not exclude local protein–DNA heavy-atom overlaps. Here 10/10 DNA models contain **local overlaps below the global clash-flag threshold** (143 pairs <2.0 Å; 53 <1.5 Å; minimum 0.38 Å).

Top overlap residues (all <2.0 Å atom pairs, both DNA conditions): res 56 (25 pairs), res 64 (17 pairs), res 54 (16 pairs), res 53 (15 pairs), res 68 (15 pairs), res 52 (13 pairs), res 11 (8 pairs), res 55 (6 pairs), res 71 (6 pairs), res 19 (5 pairs). Minimum distance example: 71 TYR–C23 DT 0.9 Å; 26 TYR–C12 DG 1.48 Å; 71 TYR–C23 DT 1.55 Å. The `has_clash` summary flag is 0.0 in all 15 models because the global clash threshold is not crossed; it does not report these local overlaps below the global clash-flag threshold.

### 3.6 `ranking_score` inversion — a ranking–interface-metric mismatch (not an algorithm defect)

**Table 6.** AF3 `ranking_score` per model.

| Condition | m0 | m1 | m2 | m3 | m4 | max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| apo | 0.45 | 0.42 | 0.32 | 0.30 | 0.26 | **0.45** |
| native | 0.40 | 0.36 | 0.35 | 0.34 | 0.28 | **0.40** |
| gcex | 0.37 | 0.35 | 0.33 | 0.31 | 0.30 | **0.37** |

The highest `ranking_score` among all 15 models belongs to the DNA-free **apo m0 (0.45)**, above the best native dsDNA complex (0.40) and the best G/C-exchanged complex (0.37); apo m0 outranks 10/10 DNA complex models. The official AF3 ranking score is `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`. Because the DNA-free apo model has a higher pTM and fraction_disordered, this ordering is an expected **ranking–interface-metric mismatch**, not an algorithm defect; interface metrics (chain-pair ipTM and PAE) are reported separately. Ranking-based model selection would nevertheless pick the ligand-free model.

### 3.7 Figures

- Figure 1 — `figures/fig1_code_matrix_33of33.png`: Phase-1 33/33 code matrix, repeat arrays with third bases, genome funnel, verification summary.
- Figure 2 — `figures/fig2_apo_vs_dna_15models.png`: apo vs native vs G/C-exchanged — pLDDT, AA_PAE, pTM, chain-pair ipTM, PAE A→strand, DNA pLDDT.
- Figure 3 — `figures/fig3_clash_ranking_pos4_slip.png`: global `has_clash` flag vs local overlaps below the global threshold, `ranking_score` inversion, pos4 contact-slip map. (Figure files are unchanged from v1.0.0.)

## Supplementary Section S1. Cross-engine sensitivity analysis — Boltz-2 Scientific 5 vs 5 (v1.2.0; added 2026-12-29)

### S1.1 What was run, and why this is a sensitivity analysis rather than validation

After the AF3 audit (§2–§3), the same three-sequence system was run on a second structure-prediction engine, **Boltz-2** (boltz-community 2.10.12; boltz2nb 2.1.4; Colab Tesla T4, 15.6 GB), on 2026-12-29 07:58 KST (G/C-exchanged; UTC 2026-12-28T22:58:23Z) and 08:08 KST (native; UTC 2026-12-28T23:08:39Z). Chain A is the same 75-aa FamA_1 array, chain B the same 40-nt top strand and chain C the same 40-nt bottom strand as in the AF3 inputs (native repeat `CTGACTGACTCACTGACTCA`, third bases GGCGC; G/C-exchanged repeat `CTCACTCACTGACTCACTGA`, third bases CCGCG). The run is the **Boltz-2 Scientific preset**: `diffusion_samples=5`, `recycling_steps=5`, `sampling_steps=200`, `step_scale=1.638`, `max_msa_seqs=8192`, `subsample_msa=True` (`num_subsampled_msa=1024`), `msa_pairing_strategy=greedy`, `max_parallel_samples=5`, `write_full_pae=True`, `output_format=pdb`, `--use_msa_server`, `use_potentials=True`; `--seed` was not set (Boltz-2 default) and no template entries were given. This yields **5 models per DNA sequence (5 vs 5)**.

**Conditions that must be stated with every number.** (i) `step_scale=1.638`, which differs from the Boltz-2 default of 1.5; (ii) `use_potentials=True` — inference-time potentials are active, so the `<2.0 Å` contact result below is **not a pure accuracy comparison** with AF3 (which had no potentials); (iii) `--use_msa_server` on a single-sequence input returned the query sequence only — the MSA CSV has two identical query rows, i.e. **1 unique sequence; query-only single-sequence MSA**; (iv) one run per DNA sequence with no explicit random seed, so the 5 diffusion samples per run are not biological replicates; (v) **models m0–m4 are ordered by `confidence_score` descending** (monotone non-increasing verified in both conditions): model index is a confidence rank, not a paired replicate across conditions — no paired-sample comparison and **no inferential p-values** are reported; (vi) there is no Boltz-2 apo run, so no apo comparison is made. Earlier exploratory 1-sample runs (`recycling_steps=3`, `diffusion_samples=1`, `use_potentials=False`; native, G/C-exchanged ×2) are archived under `data/boltz2/exploratory_1samp/` for provenance only and are excluded from the comparison.

### S1.2 Index direction — verified against the raw arrays and the v2.10.12 source

`pair_chains_iptm` and `pair_chains_pae` use opposite index conventions in the same JSON file. In Boltz-community 2.10.12 (`src/boltz/model/layers/confidence_utils.py`), `compute_ptms` builds the chain-pair mask as `(asym_id[:, None, :] == idx1) * (asym_id[:, :, None] == idx2)` — columns = chain idx1, rows = chain idx2 — and the PAE matrix has rows = aligned token, columns = scored token. Hence **`pair_chains_iptm[0][1]` is internally rows B × columns A: protein A scored in the frame of DNA chain B**. `compute_pae_summaries` uses `(asym_id.unsqueeze(-1) == idx1)` [rows] × `(asym_id.unsqueeze(-2) == idx2)` [columns], so **`pair_chains_pae[0][1]` is rows A × columns B: contact-weighted mean PAE of DNA B scored when aligned on protein A** (the conventional A→B PAE direction). The same `[0][1]` entry therefore refers to opposite alignment frames in the two matrices.

**Empirical re-check from the raw `pae_*.npz` (all 10 models).** (a) An ordinal iPTM approximation computed from the PAE matrix with the same `tm_function` (N_res = 155 → d0 = 1.24·(155−15)^(1/3)−1.8 = 4.6387) is larger for rows B/C × columns A than for rows A × columns B/C in **10/10 models** — the same ordering as `pair_chains_iptm[0][1] > pair_chains_iptm[1][0]` and `[0][2] > [2][0]` in 10/10 models (computing from expected PAE rather than the full logit distribution underestimates the absolute iPTM and is used for direction only). (b) A contact-weighted mean PAE recomputed with structure-based contact proxies (residue–nucleotide heavy-atom distance <8 Å) matches the A-row block in **10/10 models** (mean |Δ| = 0.21 Å for the direct A-row assignment vs 1.03 Å for the transposed assignment). All values below are therefore labelled by internal frame: **strand-averaged pair-ipTM** = mean of `pair_chains_iptm[0][1]` and `[0][2]` (protein A scored in the DNA B or C frame); **mean PAE** = mean of the two A-row blocks `pae[A→B]` and `pae[A→C]` (DNA scored when aligned on protein A); the PAE minima use the same A-row blocks.

### S1.3 Per-model results and summary statistics (5 vs 5)

Median over the 5 models per condition (ranges in parentheses; Table S1 lists all 10 models; m0–m4 = confidence rank): **strand-averaged pair-ipTM** 0.594 (0.521–0.835) native vs **0.803** (0.765–0.841) G/C-exchanged; **mean PAE (A-row blocks)** 14.29 Å (6.67–16.43) vs **7.38 Å** (6.40–8.31).

**PAE minima — two separate definitions.** ① strand-wise minima averaged, i.e. per model mean of `min pae[A→B]` and `min pae[A→C]`: median **7.205 Å** vs **3.155 Å**. ② block-global minimum, i.e. per model global minimum over the same two A-row blocks `pae[A→B] ∪ pae[A→C]`: median **7.09 Å** vs **3.06 Å**. (A four-block union that also includes `pae[B→A]` and `pae[C→A]` gives 7.09 vs 3.01 Å.)

**Other per-model quantities (medians).** Mean protein Cα pLDDT 41.1 (native; 39.5–44.7) vs 44.4 (G/C-exchanged; 43.5–45.0); `confidence_score` 0.617 vs 0.655; protein–DNA heavy-atom contacts **<2.0 Å: 0/10 models, 0 pairs** (minimum distance **2.40–2.44 Å**; native 2.41–2.44, G/C-exchanged 2.40–2.44); 2.0–3.5 Å contacts median 110 vs 107 (range 96–121 vs 91–116); <4.0 Å pairs median 243 vs 246. The reverse-direction entries (`pair_chains_iptm[1][0]`/`[2][0]`; DNA scored in the protein-A frame) have medians 0.467 vs 0.671; both conventions are recorded in the CSV/JSON.

**Table S1.** Boltz-2 Scientific 5 vs 5 per-model values (m0–m4 = `confidence_score` rank; all numbers recomputed from `data/boltz2/`).

| Cond | m | conf. | pTM | ipTM | strand-avg pair-ipTM | mean PAE (Å) | PAE min ① (Å) | PAE min ② (Å) | Cα pLDDT | <2 Å | 2–3.5 Å | <4 Å | min d (Å) | PAE A→B mean | PAE A→C mean |
| :-: | :-: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B2-N | 0 | 0.664 | 0.783 | 0.797 | 0.820 | 6.97 | 2.832 | 2.78 | 44.7 | 0 | 121 | 290 | 2.41 | 6.94 | 7.00 |
| B2-N | 1 | 0.662 | 0.798 | 0.811 | 0.835 | 6.67 | 2.573 | 2.50 | 43.7 | 0 | 96 | 247 | 2.43 | 6.64 | 6.70 |
| B2-N | 2 | 0.617 | 0.644 | 0.624 | 0.594 | 14.29 | 7.205 | 7.09 | 41.1 | 0 | 110 | 236 | 2.44 | 14.22 | 14.36 |
| B2-N | 3 | 0.616 | 0.648 | 0.630 | 0.588 | 14.83 | 7.385 | 7.11 | 39.8 | 0 | 100 | 221 | 2.43 | 14.76 | 14.89 |
| B2-N | 4 | 0.606 | 0.603 | 0.577 | 0.521 | 16.43 | 9.491 | 9.26 | 39.5 | 0 | 116 | 243 | 2.41 | 16.35 | 16.51 |
| B2-G | 0 | 0.662 | 0.799 | 0.814 | 0.841 | 6.40 | 2.461 | 2.38 | 44.4 | 0 | 116 | 260 | 2.40 | 6.37 | 6.43 |
| B2-G | 1 | 0.656 | 0.755 | 0.763 | 0.783 | 7.94 | 3.403 | 3.29 | 44.5 | 0 | 91 | 226 | 2.40 | 7.90 | 7.99 |
| B2-G | 2 | 0.655 | 0.768 | 0.777 | 0.803 | 7.38 | 3.155 | 3.06 | 44.0 | 0 | 105 | 230 | 2.40 | 7.35 | 7.41 |
| B2-G | 3 | 0.654 | 0.763 | 0.749 | 0.765 | 8.31 | 3.574 | 3.57 | 45.0 | 0 | 112 | 267 | 2.41 | 8.27 | 8.35 |
| B2-G | 4 | 0.654 | 0.778 | 0.787 | 0.810 | 7.18 | 3.029 | 3.01 | 43.5 | 0 | 107 | 246 | 2.44 | 7.14 | 7.22 |

### S1.4 The score distributions overlap — nested thresholds and two high-confidence native samples

Ordered by confidence rank (3 dp), native strand-averaged pair-ipTM values are 0.820, 0.835, 0.594, 0.588, 0.521 and G/C-exchanged values are 0.841, 0.810, 0.803, 0.784, 0.765. **Two native samples reach the G/C-exchanged range** (native m0 0.8199 and m1 0.8349 lie within the G/C-exchanged distribution and exceed 3 of its 5 samples). Nested threshold counts on the strand-averaged pair-ipTM (3-dp tabulated values): ≥0.75 **2/5 vs 5/5**; ≥0.80 **2/5 vs 3/5**; ≥0.82 **2/5 vs 1/5** (the ordering reverses; with the unrounded native m0 value 0.81986 the ≥0.82 count is 1/5 vs 1/5 — a tie; using the per-model maximum of the two strand values it is 2/5 vs 1/5). The separation of the medians therefore comes mainly from three low-scoring native samples (m2–m4), not from a gap between the upper ends of the two distributions. We report this only as **score heterogeneity within one run**; no physical state, binding probability or preference is inferred from it.

**Recommended wording (kept verbatim).** *"In one query-only Boltz-2 run per DNA sequence, the G/C-exchanged construct showed a higher median strand-averaged pair-ipTM (0.803 vs 0.594) and lower median mean PAE (7.38 vs 14.29 Å) than the native construct. The score distributions overlapped, with two native samples achieving comparably high interface confidence. These observations do not establish differential binding affinity or base-specific recognition."*

### S1.5 Cross-engine comparison with the AF3 audit (same definitions)

The same quantities recomputed from the unchanged raw AF3 `full_data` PAE matrices (v1.0.0 inputs): strand-averaged pair-ipTM median 0.070 native vs 0.070 G/C-exchanged (range 0.06–0.08; 0/5 models at ≥0.75); mean PAE (A-row blocks) 25.37 vs 25.94 Å; PAE minimum ① 13.40 vs 13.70 Å and ② 13.2 vs 13.6 Å; median Cα pLDDT 73.91 vs 74.89.

**`<2.0 Å` heavy-atom contacts:** AF3 **10/10 models, 143 pairs** (53 <1.5 Å; minimum 0.38 Å; native 121 pairs, G/C-exchanged 22 pairs) vs Boltz-2 **0/10 models, 0 pairs** (minimum 2.40–2.44 Å). **This difference cannot be read as a pure accuracy comparison** because Boltz-2 ran with `use_potentials=True` and AF3 did not.

The two engines differ in the direction and magnitude of the interface-confidence summaries: in AF3, native and G/C-exchanged are indistinguishable across 31 compared metrics (chain-pair ipTM 0.06–0.08), whereas in this single query-only Boltz-2 run per DNA sequence the G/C-exchanged construct has the higher median interface confidence (§S1.3–S1.4). The very low absolute pLDDT of the Boltz-2 models (Cα 39.5–45.0 vs AF3 72.4–75.3) coincides with the query-only single-sequence MSA; however, the actual internal MSA depth used by AlphaFold Server is not verified here (the exported AF3 a3m contains 445 paired / 1013 unpaired rows), so the pLDDT gap is not attributed to MSA depth alone — engine calibration may also contribute. Low local pLDDT and high inter-chain ipTM are different quantities and may coexist without logical inconsistency. Because the engines disagree in this respect, this section is an **engine-choice sensitivity analysis**; it is not an independent confirmation of structure, and it does not show that the two engines return identical structural conclusions.

### S1.6 What these observations do not establish

They do not establish differential binding affinity or base-specific recognition; they do not imply that the G/C-exchanged construct is preferred, that binding is tighter, a binding probability, or free-energy favorability; they do not imply two physical binding states from score heterogeneity; and they do not refute Conjecture #135 (no affinity measurement; 75-aa fragment; one run per sequence; no apo run; no seed replication). Recommended but not yet run: independent random-seed repeats (highest priority for any reproducibility claim), a Boltz-2 apo run (required for any DNA-associated claim in this engine), and an AT-only control (low priority).

### S1.7 Figure and files

- Figure 4 — `figures/fig_boltz2_sensitivity.{png,pdf}`: (A) strand-averaged pair-ipTM per model for AF3 and Boltz-2 with nested thresholds; (B) mean PAE (A-row blocks); (C) the two PAE-minimum definitions; (D) `<2.0 Å` heavy-atom contacts. (Frozen figures 1–3 are unchanged from v1.0.0.)
- Machine-readable numbers: `results/boltz2_sensitivity_v1_2_0.json` and `results/boltz2_sensitivity_v1_2_0.csv` (10 models), recomputed from `data/boltz2/` by `scripts/analyze_boltz2_sensitivity.py`; figure by `scripts/08_make_fig4_boltz2_sensitivity.py`.

## 4. Discussion and honest interpretation

1. **The sequence-level rule is real in this sample, but correlative — and coinheritance is not excluded.** The 33/33 match across 7 *E. disa* loci (5 families), re-derived from the genome, confirms the pattern of the conjecture; after removing 9 duplicate positions from identical A and B copies it is **24/24 across 5 families**. The independent audit finds that simple G/C chance is conditionally rejected (e.g., 1/40,000 with dedup + G/C fixed; 1/5,760 with 4-bp motif background; 1/2,500 with per-family independent circular shift) and that the position-specific order correspondence is strong. However, when length- and G-count-matched full-array swaps are allowed, only 4 assignments exist and **p = 0.25**, so **excluding coinheritance fails for lack of statistical power**; the effective sample size is n_eff 21.35 / 7.51 / 4.56 / 1.56–2.34 depending on the correlation model, and the true number of independent events is unknown. The Thr7 exception is applied 0 times (33 E. disa units; 115 B. piniaria units) and remains unverified. The original post notes coinheritance as a limitation as well.
2. **AF3 shows a DNA-associated change in predicted structure of the 75-aa array.** Adding either dsDNA is associated with an increase in predicted confidence (Cα pLDDT 64.7–65.4 → 72.4–74.5 / 74.1–75.3; within-protein PAE median 19.6–21.4 → 6.9–7.2 / 6.9–7.3 Å; pTM 0.25–0.27 → 0.31–0.32) in all 5 models per condition. Because each condition is a single seed (5 diffusion samples = effectively n = 1 per condition; condition and seed effects not separable), this is exploratory descriptive separation and supports only the weak statement that the array shows a DNA-associated change in predicted structure.
3. **No base-specific readout is detected (exploratory descriptive).** If the code were read as proposed, the native dsDNA should be preferred over the G/C-exchanged dsDNA at the canonical register. Instead: no metric of 31 shows complete 5-vs-5 separation; the G/C-exchanged condition has a slightly higher mean pLDDT; the canonical register is reproduced by 0/10 models; only 2/50 pos4 residue instances contact the canonical third-base position, and the code letters match in 1/50 (native) and 1/50 (G/C-exchanged, via the opposite strand). The peptide sits in the groove with a register that slips and flips polarity among models — consistent with the STPR shape-readout caution (5D23/5D2Q/5D2S), not with base-specific readout in this 75-aa fragment. Interface prediction confidence (chain-pair ipTM 0.06–0.08) is low in both conditions.
4. **Why this is not a disproof.** The modelled fragment is only 75 aa (5 units); the full FamA_1 ORF is 1034 aa (FamA_2 1863 aa carries a PIF1 helicase domain and the identical array). AF3 was run with a single seed per condition (5 diffusion samples = pseudo-replicates, effective n = 1 per condition; condition and seed effects not separable), and only 3 of 6 designed conditions were executed — the reversed-array, unit-swap and H↔N mutant controls (seeds 135003–135005) were not run. AF3 does not report binding affinity and does not prove or disprove binding; the duplex is short (40 bp, 20-bp repeat array); no wet-lab data exist.
5. **Methodological findings.** (i) `has_clash = 0.0` uses a global clash criterion (>50% of a chain or >100 clashing atoms) and was returned in 15/15 models although 10/10 DNA models contain sub-2.0 Å protein–DNA heavy-atom overlaps (143 pairs; 53 <1.5 Å; minimum 0.38 Å) — local overlaps below the global clash-flag threshold, so the flag cannot be used as evidence of a clash-free model. (ii) `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` was highest for the apo m0 model (0.45), above both DNA complexes — an expected ranking–interface-metric mismatch, not an algorithm defect. (iii) Interpreting a DNA-associated change in predicted structure without a composition- and structure-matched base-exchange control would have been misleading: the G/C-exchanged control shows an equally large change in predicted confidence. (iv) `useStructureTemplate: false` blocks templates only at inference time; MSA and learned memory are retained.
6. **Cross-engine sensitivity (v1.2.0, Boltz-2 Scientific 5 vs 5; §S1).** On the same three sequences, the Boltz-2 Scientific run (query-only MSA, 5 diffusion samples per DNA sequence, `use_potentials=True`, `step_scale=1.638`, confidence-ranked models, no seed) gave higher median strand-averaged pair-ipTM (0.803 vs 0.594) and lower median mean PAE (7.38 vs 14.29 Å) for the G/C-exchanged construct than for native, and 0/10 models with <2.0 Å contacts (min 2.40–2.44 Å). The score distributions overlapped (two native samples reached the G/C-exchanged range), the nested threshold counts change with the threshold (≥0.75 2/5 vs 5/5; ≥0.80 2/5 vs 3/5; ≥0.82 2/5 vs 1/5 on 3-dp values, tie on the unrounded value), and the `pair_chains_iptm` / `pair_chains_pae` index directions are opposite in the same JSON (verified from raw arrays and v2.10.12 source; §S1.2). The engine therefore changes the interface-confidence outcome relative to AF3 (where native and G/C-exchanged are indistinguishable); this is a sensitivity analysis, not an independent confirmation of structure, and it does not establish differential binding affinity or base-specific recognition.

## 5. Limitations and self-refutation

1. Single *E. disa* representative (FamA_1, 75 aa); full-length transposase and other species/families were not modelled.
2. **Single-seed pseudo-replication:** one seed per condition; the 5 diffusion samples per condition are pseudo-replicates (effectively n = 1 per condition; condition and seed effects are not separable), not biological replicates. All 5/5, 15/15 and 0/31 counts are exploratory descriptive separation only; no confirmatory significance test is claimed.
3. Only 3 of 6 prepared conditions executed; reversed, unit-swap, H↔N mutant controls are packaged as NOT EXECUTED.
4. The 40-bp dsDNA contains a 20-bp repeat array (5 repeats) flanked by 10 bp each side; longer DNA or the full transposon end could change the register.
5. AF3 outputs do not measure affinity; a negative readout does not refute the conjecture; a positive readout would not have proven binding.
6. Phase-1 statistics of the original post (90/156, 52/79, 88/107 etc.) were not recomputed. *B. piniaria* cross-species reproduction is unconfirmed: the representative predicted string `CCGGGGGGCC` is a palindrome (7/10 both directions; circular-shift max 9/10; G/C-fixed p = 0.2619; circular-shift p = 0.3000), and 5 same-length-deduplicated ORFs aggregate 17/33 proposed < 19/33 reverse < 26/33 unconditional G (conditional p = 0.4107; original long-read 14/17 is a separate dataset).
7. Prior-audit search is scoped to the named public indexes (GitHub code search was unauthenticated/401; OpenAlex q2–q4 returned HTTP 429).
8. **Phylogenetic non-independence and effective sample size:** 9 of 33 positions (27.3%) are identical A/B copies; after deduplication 24/24 across 5 families remain. n_eff is 21.35 / 7.51 / 4.56 / 1.56–2.34 under increasing correlation assumptions, and the number of independent evolutionary events cannot be fixed from current data. Excluding coinheritance fails (p = 0.25 under length- and G-count-matched full-array swaps; insufficient statistical power).
9. **Thr7 exception rule unverified:** Asn+Thr7→G is applied 0 times in 33 E. disa units and 115 B. piniaria units; removing it keeps 33/33, but the pre-specified exception itself is unverified (post-hoc adjusted p 0.000025–0.002000 under G/C-fixed search).
10. **Selection bias undetermined:** the early `array_loci_analysis.json` lists 16 candidate ORFs vs 14 P-anchored array-bearing ORFs in the report (2 non-P-anchored 3-unit candidates excluded), and 4/7 final repeat arrays match the early strict CT[GC]A list verbatim; boundary re-alignment explains this but the full selection history cannot be reconstructed (§2.6.5; `docs/phase1-audit-2026-12-28.md` addendum).
11. No wet-lab experiments; not peer reviewed; **v1.2.0 local revision** of the public preprint v1.0.0 (Version DOI [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857); Concept DOI [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856)); not pushed, no new Release/tag/Zenodo record/DOI. AF3 output coordinates are not redistributed.
12. **Boltz-2 cross-engine sensitivity (v1.2.0) limitations:** one run per DNA sequence with no explicit random seed (5 diffusion samples per run, models m0–m4 confidence-ranked — not paired replicates; no inferential p-values); query-only single-sequence MSA (1 unique sequence); `use_potentials=True` and `step_scale=1.638` (default 1.5); no Boltz-2 apo run; no independent seed repeats; the AF3 vs Boltz-2 `<2.0 Å` contact difference is confounded by the potentials setting; absolute pLDDT differs strongly between engines and the AF3 internal MSA depth is not verified (exported a3m: 445 paired / 1013 unpaired rows).

## 6. Reproducibility and file map

```bash
cd publish/conj135-helitron-15aa-audit
python3 scripts/01_analyze_af3_15models.py --af3-root ../../research/conjecture-135
python3 scripts/02_make_fig1_code_matrix.py
python3 scripts/03_make_fig2_apo_vs_dna.py
python3 scripts/04_make_fig3_clash_ranking_pos4_slip.py
python3 scripts/analyze_boltz2_sensitivity.py
python3 scripts/08_make_fig4_boltz2_sensitivity.py
CONJ135_UPDATE_TS="2026-12-29 10:00 KST" python3 scripts/05_write_manuscript_md.py
CONJ135_UPDATE_TS="2026-12-29 10:00 KST" python3 scripts/06_build_ko_pdf.py
python3 scripts/07_verify_package.py --write-manifest
```

| Path | Content |
| --- | --- |
| `results/verified_numbers.json` | all per-model values, ranges, comparisons, delta-vs-apo, clash analysis, ranking inversion, contact-slip map, base pairing, Phase-1 recheck |
| `results/independent_audit_v1_1_0.json` | v1.1.0 independent statistical audit numbers (family coordinates, dedup 24/24, n_eff, Thr7 audit, chance models, controls, B. piniaria, reconciliation; raw `data/phase1/` unchanged) |
| `results/boltz2_sensitivity_v1_2_0.json` · `.csv` | v1.2.0 Cross-engine sensitivity analysis — Boltz-2 Scientific 5 vs 5 per-model and summary values, definitions, index-direction verification, AF3 comparison, threshold counts (recomputed from `data/boltz2/`) |
| `results/af3_15model_table.csv` | 15-model table |
| `results/pos4_contact_slip_map.csv` | 50-row pos4 nearest-base/contact table |
| `results/per_residue_plddt_min_dist.csv` | 75-residue pLDDT / min-distance profile |
| `results/sha256_manifest.txt` | SHA-256 manifest of every package file (except .git and the manifest) |
| `inputs/` | 3 executed AF3 JSONs + metadata + FASTA; `inputs/not_executed/` 3 unexecuted JSONs; `inputs/EXECUTION_STATUS.json` |
| `data/phase1/` | Phase-1 machine-readable snapshots (families, scan hits, validation, prior audit, template circularity, summary) |
| `data/boltz2/` | v1.2.0 lightweight Boltz-2 raw outputs: `sci5/` (5 vs 5: run_context, status, confidence JSON, PAE/Plddt NPZ, gzipped PDB, query-only MSA CSV) and `exploratory_1samp/` (three 1-sample exploratory runs) + README |
| `docs/phase1-audit-2026-12-28.md` | Phase-1 audit report + v1.1.0 addendum (16 vs 14 ORF; 4/7 CT-repeat reconciliation) |
| `figures/` | 4 figures, 300 dpi PNG + PDF (figures 1–3 frozen from v1.0.0; `fig_boltz2_sensitivity` added in v1.2.0) |
| `scripts/` | 9 reproduction/verification scripts + README (`analyze_boltz2_sensitivity.py`, `08_make_fig4_boltz2_sensitivity.py` added in v1.2.0) |

## 7. References

1. Anthropic — *Claude Conjectures — Conjecture #135: Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code*, Version 2, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/135> (content_sha256 `9bfca3e5d8f76bd7e9775f4d219f36831129a93ce93dbd75be4f350d96c69c95`).
2. Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162).
3. Gilboda (@gilboda1), Ph.D. — *#135 곤충 Helitron 15-aa 반복 단위 코드 — 1단계 정밀 해부 (Phase 1 Audit)*, 2026-12-28, `docs/phase1-audit-2026-12-28.md`.
4. Abramson, J. et al. — *Accurate structure prediction of biomolecular interactions with AlphaFold 3*, Nature 630, 493–500 (2024).
5. Google DeepMind — AlphaFold Server Output Terms of Use, `terms_of_use.md`, <https://alphafoldserver.com/output-terms>.
6. Grabundzija, I. et al. — *A Helitron transposon reconstructed from bats reveals a novel mechanism of genome shuffling in eukaryotes*, Nat. Commun. 7, 10716 (2016) (Helraiser; PDB 7LCC).
7. Yu, B. et al. — *Structural basis of DNA recognition by the FMBP-1 STPR domain*, Nucleic Acids Res. (2016) (PDB 5D23, 5D2Q, 5D2S).
8. NCBI Datasets — *Erebia disa* assembly GCA_964271725.1; *Bupalus piniaria* assembly GCA_977969895.1.
9. Pfam — PF14214 `Helitron_like_N` (Pfam 36.0, HMM `Helitron_like_N.hmm`).
10. Passaro, S., Corso, G., Wohlwend, J. et al. — *Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction*, bioRxiv, 18 Jun 2025, DOI [10.1101/2025.06.14.659707](https://doi.org/10.1101/2025.06.14.659707); Boltz-community 2.10.12 (Novel-Therapeutics/boltz-community, tag v2.10.12, MIT licence).

## Appendix A. Per-model table (15 models)

| Cond | m | seed | pTM | ipTM | rank | has_clash | Cα pLDDT | all pLDDT | AA_PAE med | A–B ipTM | A–C ipTM | PAE A→B med/min | PAE A→C med/min | DNA pLDDT | <4 Å | <2 Å | min dist | contacts repeat/flank | canonical pos4 | polarity |
| :-: | :-: | ---: | ---: | ---: | ---: | :-: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | --- | :-: | --- |
| N | 0 | 135001 | 0.32 | 0.22 | 0.40 | 0.0 | 73.91 | 68.82 | 6.9 | 0.08 | 0.08 | 26.7/12.7 | 26.7/12.6 | 52.00 | 393 | 10 | 0.90 | 15/5 | 0 | antiparallel |
| N | 1 | 135001 | 0.32 | 0.21 | 0.36 | 0.0 | 74.52 | 69.41 | 7.0 | 0.08 | 0.08 | 27.2/12.6 | 27.3/12.9 | 52.07 | 286 | 2 | 1.26 | 15/4 | 0 | parallel |
| N | 2 | 135001 | 0.31 | 0.20 | 0.35 | 0.0 | 72.69 | 67.66 | 7.2 | 0.07 | 0.07 | 26.6/13.6 | 26.9/13.2 | 50.11 | 608 | 53 | 0.53 | 13/1 | 1 | antiparallel |
| N | 3 | 135001 | 0.32 | 0.20 | 0.34 | 0.0 | 72.41 | 67.49 | 7.0 | 0.07 | 0.07 | 27.9/14.2 | 27.9/14.5 | 50.76 | 556 | 54 | 0.38 | 8/8 | 0 | antiparallel |
| N | 4 | 135001 | 0.31 | 0.18 | 0.28 | 0.0 | 74.21 | 69.12 | 6.9 | 0.06 | 0.06 | 28.4/15.4 | 28.3/15.7 | 50.51 | 318 | 2 | 1.35 | 12/8 | 0 | antiparallel |
| G | 0 | 135002 | 0.31 | 0.20 | 0.37 | 0.0 | 75.14 | 69.93 | 7.0 | 0.07 | 0.07 | 27.9/13.4 | 27.9/13.2 | 50.79 | 300 | 2 | 1.38 | 15/5 | 0 | parallel |
| G | 1 | 135002 | 0.32 | 0.20 | 0.35 | 0.0 | 74.69 | 69.55 | 6.9 | 0.07 | 0.07 | 27.9/14.7 | 27.8/15.7 | 51.19 | 343 | 10 | 1.33 | 12/7 | 0 | antiparallel |
| G | 2 | 135002 | 0.31 | 0.18 | 0.33 | 0.0 | 74.89 | 69.68 | 7.2 | 0.07 | 0.07 | 28.0/13.9 | 27.9/14.1 | 50.61 | 249 | 5 | 1.48 | 15/5 | 0 | parallel |
| G | 3 | 135002 | 0.31 | 0.20 | 0.31 | 0.0 | 74.14 | 68.99 | 7.3 | 0.07 | 0.07 | 27.5/13.6 | 27.6/13.8 | 50.72 | 278 | 3 | 1.51 | 16/4 | 0 | parallel |
| G | 4 | 135002 | 0.32 | 0.20 | 0.30 | 0.0 | 75.25 | 70.02 | 7.0 | 0.08 | 0.08 | 26.4/12.8 | 26.4/12.6 | 51.99 | 286 | 2 | 1.47 | 17/1 | 1 | parallel |
| A | 0 | 135006 | 0.27 | — | 0.45 | 0.0 | 65.19 | 60.74 | 19.6 | — | — | —/— | —/— | — | — | — | — | —/— | — | — |
| A | 1 | 135006 | 0.26 | — | 0.42 | 0.0 | 65.36 | 60.86 | 19.7 | — | — | —/— | —/— | — | — | — | — | —/— | — | — |
| A | 2 | 135006 | 0.25 | — | 0.32 | 0.0 | 64.95 | 60.57 | 21.1 | — | — | —/— | —/— | — | — | — | — | —/— | — | — |
| A | 3 | 135006 | 0.25 | — | 0.30 | 0.0 | 65.31 | 60.88 | 21.4 | — | — | —/— | —/— | — | — | — | — | —/— | — | — |
| A | 4 | 135006 | 0.25 | — | 0.26 | 0.0 | 64.72 | 60.37 | 21.4 | — | — | —/— | —/— | — | — | — | — | —/— | — | — |

## Appendix B. Phase-1 33/33 matrix — per-position cells

| Family | Repeat 1 | Repeat 2 | Repeat 3 | Repeat 4 | Repeat 5 |
| --- | :-: | :-: | :-: | :-: | :-: |
| FamA_1 | H5→G (obs G) ✓ | H4→G (obs G) ✓ | N3→C (obs C) ✓ | H2→G (obs G) ✓ | N1→C (obs C) ✓ |
| FamA_2 | H5→G (obs G) ✓ | H4→G (obs G) ✓ | N3→C (obs C) ✓ | H2→G (obs G) ✓ | N1→C (obs C) ✓ |
| FamC | H5→G (obs G) ✓ | N4→C (obs C) ✓ | H3→G (obs G) ✓ | N2→C (obs C) ✓ | N1→C (obs C) ✓ |
| FamB_1 | H4→G (obs G) ✓ | H3→G (obs G) ✓ | N2→C (obs C) ✓ | H1→G (obs G) ✓ | — |
| FamB_2 | H4→G (obs G) ✓ | H3→G (obs G) ✓ | N2→C (obs C) ✓ | H1→G (obs G) ✓ | — |
| FamG | H5→G (obs G) ✓ | N4→C (obs C) ✓ | N3→C (obs C) ✓ | H2→G (obs G) ✓ | N1→C (obs C) ✓ |
| FamF | N5→C (obs C) ✓ | N4→C (obs C) ✓ | H3→G (obs G) ✓ | H2→G (obs G) ✓ | H1→G (obs G) ✓ |

## Appendix C. Phase-1 primary facts and file provenance

- Page JSON: `raw` snapshot `page_135_live.json` (32,442 B, md5 `aa9b6d8a6156b13241329357cf8f87b9`), v2, status conjecture, released 2026-12-17T16:20:17Z, content_sha256 `9bfca3e5…c69c95`.
- Genome scanned: GCA_964271725.1 (*E. disa*, 584,058,884 bp, 46 sequences, 330,957 ORFs ≥100 aa, 81 PF14214 hits, **14 P-anchored array-bearing ORFs** = 16 raw candidates in `array_loci_analysis.json` − 2 non-P-anchored 3-unit candidates, §2.6.5); secondary GCA_977969895.1 (*B. piniaria*, 385,375 ORFs, 45 hits, 18 array-bearing ORFs; matching unconfirmed: representative 7/10 is a palindrome, 5-ORF aggregate 17/33 vs 26/33 unconditional G, conditional p = 0.4107).
- Phase-1 snapshots in `data/phase1/`: `summary.json`, `GCA_964271725.1_representative_families.json`, `GCA_964271725.1_array_loci_analysis.json`, `GCA_964271725.1_helitron_like_N_hits.json`, `GCA_977969895.1_array_families.json`, `GCA_977969895.1_helitron_like_N_hits.json`, `inputs_validation.json`, `prior_audit_summary.json`.
- All AF3 numbers in this manuscript are recomputed from local files by `scripts/01_analyze_af3_15models.py` (v1.0.0 build artifacts frozen; see `results/verified_numbers.json` and `results/sha256_manifest.txt`); the 2026-12-28 independent audit numbers are recorded in `results/independent_audit_v1_1_0.json` and were re-derived where structural (dedup 24/24, Thr7 0, reverse/shift controls 15/33, 11/33, 11/33, 16 vs 14, 4/7).

*Updated: 2026-12-29 10:00 KST · 업데이트: 2026-12-29 10:00 KST · Version 1.2.0 · local revision of v1.0.0 published preprint (v1.0.0 Version DOI 10.5281/zenodo.25711857; Concept DOI 10.5281/zenodo.25711856; no new DOI) · v1.1.0 audit + v1.2.0 Cross-engine sensitivity analysis (Boltz-2 Scientific 5 vs 5) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561*

