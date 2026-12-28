# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.0.0 · 업데이트: 2026-12-28 18:20 KST**

> **Status note.** This is a **public preprint package** — GitHub [jacobach5025-blip/conj135-helitron-15aa-audit](https://github.com/jacobach5025-blip/conj135-helitron-15aa-audit) (Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj135-helitron-15aa-audit/releases/tag/v1.0.0), id 500604461; tag → `d4a512c`) · Zenodo record [25711857](https://zenodo.org/records/25711857) (v1.0.0 Version DOI [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857); Concept DOI [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856)). **Three** AlphaFold Server complex jobs were executed by the author (each 5 models, 15 models in total): `CONJ135_native_array_native_dsDNA` (seed **135001**), `CONJ135_native_array_GCexchanged_dsDNA` (seed **135002**) and `CONJ135_native_array_apo` (seed **135006**), all `useStructureTemplate: false`. Three further prepared inputs (**reversed** 135003, **unit-swap** 135004, **H↔N mutant** 135005) were **NOT EXECUTED** and are kept in `inputs/not_executed/` for reproducibility only.

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-28 (KST) that independently audits Claude Conjecture #135 (*Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code*, Version 2). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** public preprint — GitHub Release v1.0.0 (id 500604461) · Zenodo record 25711857 (Version DOI [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857); Concept DOI [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856)).

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON in `results/` and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #135 was searched in public indexes on 2026-12-28 (16:20–16:45 KST; DataCite, Zenodo, GitHub repositories and issues, Europe PMC, Crossref; OpenAlex q1 returned 0 and q2–q4 HTTP 429; GitHub code search HTTP 401 unauthenticated): **no prior independent audit was found (0 teams)** within those indexes. This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #135: Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code*, Version 2, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/135> (status conjecture/Open; content_sha256 9bfca3e5…c69c95; 32,442 B).
- **NCBI Datasets** — *Erebia disa* assembly `GCA_964271725.1` (584.06 Mb, no annotation); *Bupalus piniaria* assembly `GCA_977969895.1`; additional assemblies surveyed in Phase 1 (`GCA_964271665.1`, `GCA_964276505.1`, `GCA_963855885.1`, `GCA_964270545.1`, `GCA_964187945.1`, `GCA_964275215.1`, `GCA_920104075.1`, `GCA_964338655.1`, `GCA_947579855.1`, `GCA_037576405.1`).
- **Pfam** — `PF14214` (`Helitron_like_N`, Pfam 36.0); `PF05970` (PIF1 helicase); HMM `Helitron_like_N.hmm`.
- **Grabundzija, I. et al.** — *A Helitron transposon reconstructed from bats reveals a novel mechanism of genome shuffling in eukaryotes*, Nat. Commun. 7, 10716 (2016) (Helraiser; PDB `7LCC`, cryo-EM 3.66 Å, modelled residues 110–1495).
- **Yu, B. et al.** — *Structural basis of DNA recognition by the FMBP-1 STPR domain*, Nucleic Acids Res. (2016) (PDB `5D23`, `5D2Q`, `5D2S`; 23-aa repeats, shape readout along the major groove).
- **Abramson, J. et al.** — *Nature* **630**, 493–500 (2024) — AlphaFold 3; **Google DeepMind** — AlphaFold Server Output Terms of Use (`terms_of_use.md`).
- **Phase 1 audit report by the same author** — `docs/phase1-audit-2026-12-28.md` (2026-12-28 16:55 KST) and its machine-readable snapshots `data/phase1/`.
- **Companion methodology preprint (same author)** — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162) (cited as reference [2]).

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (three completed jobs, 5 models each, 15 models total; seeds 135001, 135002, 135006).** The summary confidence metrics (ipTM/pTM, ranking_score, chain-pair ipTM, chain-pair PAE minimum, fraction_disordered, has_clash), full-data PAE matrix minima and medians, pLDDT values, distances, contacts, base-pairing and clash statistics reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/verified_numbers.json` and `figures/fig1…fig3` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.** AF3 reports neither ΔΔG nor binding affinity. AF3 does not prove binding or catalysis: **in vitro DNA binding and transposition were not tested.**
- **Template-free and chain-verification status.** All 3 submitted job requests have `useStructureTemplate: false`; no output folder contains a `templates/` directory; all 15 model mmCIFs have 0 `_ma_template` rows. Chain identity was asserted per model from the output mmCIF sequences and full-data token/atom counts: **A = 75-aa FamA_1 array, B = 40-nt DNA top strand, C = 40-nt DNA bottom strand (DNA jobs); A = 75-aa protein only (apo)**. Output chain order matched the submitted order in all three jobs (no AF3 chain rearrangement in this set); this is recorded in `results/verified_numbers.json → chain_verification`.
- **Honest-scope status.** (i) **DNA-induced folding:** adding either native or G/C-exchanged dsDNA folds the 75-aa array (Cα pLDDT 64.72–65.36 → 72.41–74.52 / 74.14–75.25; within-protein PAE median 19.6–21.4 → 6.9–7.2 / 6.9–7.3 Å; pTM 0.25–0.27 → 0.31–0.32), 5/5 models each — a single-seed (pseudo-replicate) hypothesis. (ii) **No base-specific readout:** native vs G/C-exchanged show complete 5-vs-5 separation in **0 of 31** compared metrics; the G/C-exchanged condition even has the slightly higher mean Cα pLDDT (74.82 vs 73.55; native higher in 2/25 cross pairs). (iii) **pos4 contact-slip:** canonical code register reproduced by 0/10 DNA models; canonical third-base contact (<4 Å) 2/50 residue–model pairs; code match 1/50 (top-strand base) and 2/50 (contacted base); register slips 0–20 nt and polarity flips (5 parallel / 5 antiparallel). (iv) **`has_clash = 0.0` in 15/15 models** despite protein–DNA heavy-atom overlaps <2.0 Å in 10/10 DNA models (143 pairs; 53 <1.5 Å; minimum 0.38 Å). (v) **ranking_score inversion:** apo m0 (0.45) outranks every DNA complex (native max 0.40; G/C-exchanged max 0.37). (vi) Three prepared controls (reversed, unit-swap, H↔N mutant) were NOT EXECUTED; full-length transposase and wet-lab binding were not tested; the original author's genome-wide statistics were not recomputed.

## 5. Licence scope

- **Text, scripts, figures, derived data, AF3 input JSONs:** CC BY 4.0 (`LICENSE`, `LICENSE-DATA`), copyright 2026 Gilboda (@gilboda1), to the extent they are authored works of the author.
- **AF3-derived numbers/figures:** under the AlphaFold Server Output Terms of Use and **not relicensed** under CC BY 4.0.
- **Public database records cited:** remain subject to their providers' terms; not relicensed here.
- **Raw AF3 outputs** (mmCIF, full_data, summary_confidences, msas) are **not included** in this package.

## 6. Data and privacy

No secrets, tokens, API keys, phone numbers or personal contact details are included. The package contains only public database-derived sequences/metadata and locally computed derived numbers.

---

**업데이트: 2026-12-28 18:20 KST** · v1.0.0 · published preprint · Version DOI 10.5281/zenodo.25711857 (Concept DOI 10.5281/zenodo.25711856) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
