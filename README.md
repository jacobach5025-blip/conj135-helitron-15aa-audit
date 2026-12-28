# #135 *Erebia disa* Helitron 15-aa 반복 코드 — 독립 컴퓨테이션 프리프린트 패키지: native vs G/C 교환 5′ 반복 dsDNA + apo, AF3 3조건 15모델 (template-free) (v1.0.0 공개 프리프린트; Zenodo Version DOI 10.5281/zenodo.25711857; Concept DOI 10.5281/zenodo.25711856)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25711857-brightgreen.svg)](https://doi.org/10.5281/zenodo.25711857)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25711856-blue.svg)](https://doi.org/10.5281/zenodo.25711856)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 18:20 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857)** · **Concept DOI: [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** 공개 프리프린트 — GitHub [jacobach5025-blip/conj135-helitron-15aa-audit](https://github.com/jacobach5025-blip/conj135-helitron-15aa-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj135-helitron-15aa-audit/releases/tag/v1.0.0) (id 500604461) · Zenodo record [25711857](https://zenodo.org/records/25711857) (v1.0.0) · **동반 방법론 프리프린트: [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162)**
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) (12쪽) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`results/verified_numbers.json`](results/verified_numbers.json)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**Claude Conjecture #135** (*Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code*, Version 2, 2026-12-17T16:20:17Z, <https://conjectures.claude.com/genome-gazing/135>, status conjecture/Open, `content_sha256 9bfca3e5…c69c95`, 32,442 B)에 대한 **독립 컴퓨테이션 감사**다. 원문은 15-aa 반복 단위의 네 번째 잔기(His/Asn)와 4-bp 반복의 세 번째 염기(G/C) 사이의 모듈러 코드(마지막 unit ↔ 첫 repeat; His→G, Asn→C; position 7 Thr인 Asn→G)를 제안하고, ESMFold2로 자연 배열 10개를 역순·G/C 교환 대조와 함께 모델링했다고 적으나 결과 수치는 보고하지 않았다.

1. **Phase 1 — 공개 기록 재검증** (`docs/phase1-audit-2026-12-28.md`, 기계판독 스냅샷 `data/phase1/`): *Erebia disa* GCA_964271725.1 (584.06 Mb, 주석 0)에서 6-frame ORF 330,957개 → Pfam **PF14214 `Helitron_like_N`** hmmsearch **81 hit** → **15-aa 배열 보유 ORF 14개** → **5 family · 7좌표**에서 5′ 4-bp 반복 배열 실측. 규칙(마지막 unit ↔ 첫 repeat)으로 **33/33 잔기(100%) 일치** (대표 FamA_1: units `PQSNRKAVQQYTAAH` … `PQVHRECVSRYSKTH`, pos4 `N,H,N,H,H` ↔ 반복 `CTGACTGACTCACTGACTCA`, 3번째 염기 `G,G,C,G,C`). 원문 컨센서스 코어 `VKKYQQKH`는 축자 0건(완화 6-frame 정규식 *E. disa* 35 / *Bupalus piniaria* 31 hit, ≥9/15 0건; *B. piniaria* 반복 일치는 부분 7/10, `[미확인]`). 2026-12-28 공개 인덱스 검색에서 선행 독립 감사 **0팀**(범위 한정; 우선권 주장 아님; GitHub code 401·OpenAlex q2–q4 429 기록만). 템플릿 순환성 없음(*E. disa* UniProt 0·AFDB 0; PDB 7LCC는 110–1495만 모델, N-말단 1–109 미해상; STPR 5D23/5D2Q/5D2S는 23-aa 모양 판독 선례).
2. **Phase 2 — AF3 3조건 × 5모델 = 15모델, 전부 `useStructureTemplate: false`**:

| 키 | 조건 | seed | 입력 체인 → 출력 체인 (mmCIF 검증) | 토큰 |
| :-: | --- | ---: | --- | ---: |
| **N** | FamA_1 75-aa 배열 + **native** 5′ 반복 dsDNA (3번째 `GGCGC` = 코드) | 135001 | 단백질 + DNA top + DNA bottom → **A=단백질(75 aa) · B=DNA top(40 nt) · C=DNA bottom(40 nt)** | 155 |
| **G** | 같은 배열 + **G/C 교환** dsDNA (3번째 `CCGCG` ≠ 코드) | 135002 | **A · B · C** (동일, 재배치 없음) | 155 |
| **A** | 같은 배열 단독 (apo) | 135006 | 단백질 → **A=단백질(75 aa)** | 75 |

- **템플릿-프리 검증:** `useStructureTemplate: false` 3/3; 출력 폴더 3개 모두 `templates/` 없음; **15/15 mmCIF에서 `_ma_template` 행 0**.
- **체인 검증(모델별 assert):** A = 75-aa FamA_1 배열(CA 서열); B = 제출 dna_top 40-nt(P 서열); C = dna_bottom 40-nt(P 서열); 토큰 수 A=75·B=40·C=40(DNA)/A=75(apo); 원자 수 A=628. **AF3 체인 재배치 없음**(제출 순서 그대로).
- **DNA 이중가닥 확인:** 10/10 DNA 모델에서 **40/40 Watson–Crick 염기쌍** (B–C ipTM 0.31–0.36, PAE 최소 B→C 1.5–1.8 Å).
- **미실행 3종:** `inputs/not_executed/`에 **NOT EXECUTED**로 분리 — reversed(135003), unit-swap(135004), H↔N mutant(135005). 이 패키지의 모델 수(15)에 포함되지 않음(`inputs/EXECUTION_STATUS.json`).
- **모든 지표는 원시 출력에서 코드로 재계산** → `results/verified_numbers.json` + CSV 3종 + `results/sha256_manifest.txt`.

**주장하지 않는 것:** 코드의 반증; 33/33 상관의 인과성(공동유전 가능); 염기 특이적 판독; 습식 결합; 미실행 대조·전장 transposase에 대한 결론; 원문 전 게놈 통계(90/156 등)의 재현; 우선권. → `MANUSCRIPT.md` §4–5, `NOTICE.md` §4.

---

## 2. 핵심 결과 (3조건 × 5모델 = 15모델, 전부 template-free)

### 2.1 apo 대비 DNA 유도 폴딩 — Cα pLDDT +8.4 / +9.7, 단백질 내 PAE −13.6 Å

| 지표 (5모델 범위) | **N** native dsDNA | **G** G/C 교환 dsDNA | **A** apo | Δ vs apo (평균, N / G) |
| --- | ---: | ---: | ---: | ---: |
| **단백질 Cα pLDDT** | **72.41–74.52** | **74.14–75.25** | 64.72–65.36 | **+8.44 / +9.72** |
| 단백질 all-atom pLDDT | 67.49–69.41 | 68.99–70.02 | 60.37–60.88 | +7.82 / +8.95 |
| **단백질 내 PAE 중앙값 (Å)** | **6.9–7.2** | **6.9–7.3** | 19.6–21.4 | **−13.64 / −13.56** |
| pTM | 0.31–0.32 | 0.31–0.32 | 0.25–0.27 | +0.060 / +0.058 |
| ranking_score | 0.28–0.40 | 0.30–0.37 | 0.26–0.45 | −0.004 / −0.018 |

- 두 dsDNA 조건 모두 5/5 모델에서 apo 대비 배열을 접는다(pLDDT Cα/all·PAE 중앙값·pTM에서 apo 대비 5-vs-5 완전 분리; 교환가능성 가정 시 정확 순열확률 단측 1/252). 조건당 seed 하나이므로 5모델은 의사반복.

### 2.2 native vs G/C 교환 — 31개 지표 중 완전 분리 0개 (염기 특이 판독 비분리)

| 지표 (5모델 범위) | **N** native | **G** G/C 교환 | native > G/C (25 교차쌍) |
| --- | ---: | ---: | ---: |
| chain-pair ipTM A–B / A–C | 0.06–0.08 | 0.07–0.08 | 8/25 |
| chain-pair ipTM B–C (DNA 가닥) | 0.32–0.36 | 0.31–0.36 | 15/25 |
| PAE 최소 A→B / A→C (Å) | 12.6–15.4 / 12.6–15.7 | 12.8–14.7 / 12.6–15.7 | 11/25 |
| PAE 중앙값 A→B / A→C (Å) | 26.6–28.4 / 26.7–28.3 | 26.4–28.0 / 26.4–27.9 | 12/25 |
| DNA all-atom pLDDT | 50.11–52.07 | 50.61–51.99 | 12/25 |
| 접촉 <4.0 Å (평균) | 286–608 (432.2) | 249–343 (291.2) | 21/25 |
| 접촉 <2.0 Å | 2–54 | 2–10 | 14/25 |
| 최소 단백질–DNA 거리 (Å) | 0.38–1.35 | 1.33–1.51 | 1/25 |

- **비교한 31개 지표 중 완전 5-vs-5 분리는 0개** — 모든 범위가 겹친다. G/C 교환의 평균 Cα pLDDT가 오히려 약간 높고(74.82 vs 73.55; native 우세 2/25 교차쌍), 접촉 <4 Å 평균은 native가 더 많다(432 vs 291). 염기 특이 판독의 신호는 없고, 단백질–DNA ipTM은 두 조건 모두 0.06–0.08로 낮다.

### 2.3 pos4(His/Asn) 접촉 미끄러짐 지도 — canonical register 0/10 모델

- pos4 잔기(4 N, 19 H, 34 N, 49 H, 64 H)마다 측쇄–염기 최근접 염기를 top-strand 좌표로 사상. canonical 정렬: 4↔top 29, 19↔25, 34↔21, 49↔17, 64↔13.
- **canonical register 재현 모델 0/10**; canonical 3번째 염기 접촉(<4 Å) **2/50** 쌍(native m2 N4 2.92 Å, G/C 교환 m4 N34 3.82 Å); top-strand 기준 코드 일치 **1/50**(native m2 N4); 접촉 염기 기준 **2/50**(native m2 N4 + G/C 교환 m4 N34, 반대 가닥).
- register는 canonical 대비 **0–20 nt** 미끄러지고 극성이 뒤집힌다(평행 5 / 역평행 5 모델; native 역평행 4+평행 1, G/C 교환 역평행 1+평행 4). 한 모델 안에서도 잔기마다 접촉 염기가 다르다. → `figures/fig3_clash_ranking_pos4_slip.png`, `results/pos4_contact_slip_map.csv`.

### 2.4 `has_clash = 0.0` vs 2.0 Å 미만 중원자 겹침 — DNA 10/10 모델 모순

| 조건 | has_clash = 0 | 최소 거리 <2.0 Å 모델 | <1.5 Å 모델 | 겹침 <2 Å 쌍(합) | <1.5 Å 쌍(합) | 최소 거리 (Å) | 모델당 쌍 |
| --- | :-: | :-: | :-: | :-: | :-: | --- | :-: |
| N native | 5/5 | 5/5 | 5/5 | 121 | 48 | 0.38–1.35 | 2–54 |
| G G/C 교환 | 5/5 | 5/5 | 4/5 | 22 | 5 | 1.33–1.51 | 2–10 |
| A apo (DNA 없음) | 5/5 | — | — | — | — | — | — |
| **합계** | **15/15** | **10/10 DNA** | **9/10 DNA** | **143** | **53** | **0.38** | 2–54 |

- 겹침 다발 잔기: res 56 (25쌍), res 64 (17쌍), res 54 (16쌍), res 53 (15쌍), res 68 (15쌍), res 52 (13쌍), res 11 (8쌍), res 55 (6쌍). 예: native m0 TYR71 CE2–C23 DT OP2 0.90 Å; native m1 HIS19 NE2–C19 DT C7 1.26 Å; native m2 ALA53 CA–C20 DG 0.53 Å; 최소 native m3 0.38 Å.
- `has_clash` 플래그는 이 겹침을 포착하지 못한다.

### 2.5 `ranking_score` 역전 함정

| 조건 | m0 | m1 | m2 | m3 | m4 | 최고 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **apo** | **0.45** | 0.42 | 0.32 | 0.30 | 0.26 | **0.45** |
| native | 0.40 | 0.36 | 0.35 | 0.34 | 0.28 | 0.40 |
| G/C 교환 | 0.37 | 0.35 | 0.33 | 0.31 | 0.30 | 0.37 |

- 15모델 전체 1위는 **DNA 없는 apo m0(0.45)** — apo m0가 DNA 복합체 10/10개를 앞선다. ranking 기반 선택은 리간드 없는 모델을 고른다.

### 2.6 그림 3장 (300 dpi PNG + PDF)

- **그림 1** `figures/fig1_code_matrix_33of33.png` — Phase 1 33/33 코드 매트릭스(5 family·7좌표), 반복 배열과 세 번째 염기, 게놈 스캔 퍼널(330,957 ORF → 81 PF14214 → 14 배열 ORF → 7좌표 → 33/33), 검증 요약(선행 감사 0·템플릿 순환성 0·*B. piniaria* 부분).
- **그림 2** `figures/fig2_apo_vs_dna_15models.png` — apo vs native vs G/C 교환 15모델: Cα pLDDT, 단백질 내 PAE 중앙값, pTM, chain-pair ipTM, PAE A→가닥, DNA pLDDT.
- **그림 3** `figures/fig3_clash_ranking_pos4_slip.png` — `has_clash` 모순, `ranking_score` 역전, pos4 접촉 미끄러짐 지도.

---

## 3. 정직한 자기반증·한계 (핵심)

1. **상관이지 인과 아님** — 33/33은 *E. disa* 7좌표에서 재현되나 공동유전만으로도 생길 수 있다.
2. **단일 seed(의사반복)** — 조건당 seed 1개, 5모델; 완전 분리 시 정확 순열확률 이상의 주장 없음.
3. **DNA 유도 폴딩만 지지** — AF3는 dsDNA 존재에 의해 접히는 75-aa 배열을 보여줄 뿐, 염기 특이 판독·canonical register·결합을 보이지 않는다; 반증도 아니다.
4. **75-aa 단편·40-bp dsDNA** — 전장 FamA_1 ORF는 1034 aa(FamA_2 1863 aa, PIF1 helicase 포함); 더 긴 DNA/전장은 미시험.
5. **미실행 대조 3종** — reversed·unit-swap·H↔N mutant(135003–135005)는 NOT EXECUTED.
6. **원문 통계 미재현** — 90/156, 52/79, 88/107 등; *B. piniaria* 부분 7/10은 `[미확인]`.
7. **`has_clash = 0.0`은 겹침 없음이 아님** — DNA 10/10 모델 <2.0 Å (143쌍, 53쌍 <1.5 Å, 최소 0.38 Å).
8. 습식 실험 없음; 동료심사 전; 우선권 아님; AF3 원시 출력 미재배포; **공개 프리프린트 v1.0.0 (Version DOI 10.5281/zenodo.25711857; Concept DOI 10.5281/zenodo.25711856)**.

---

## 4. 파일 목록

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 원고 (Abstract·1–7장·부록 A–C·표 13개) |
| `MANUSCRIPT_KO.pdf` | 국문 완결 PDF (12쪽; 표지·문서정보표·버전 이력·헤더/푸터에 `업데이트: 2026-12-28 17:55 KST`) |
| `NOTICE.md`, `CITATION.cff`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md` | 감사 고지, 인용, 라이선스, AF3 약관 |
| `results/verified_numbers.json` | 단일 파생 수치 파일 (15모델 행·범위·평균·비교·Δ 분기·clash·ranking 역전·pos4 미끄러짐·염기쌍·Phase 1 재검증) |
| `results/af3_15model_table.csv`, `results/pos4_contact_slip_map.csv`, `results/per_residue_plddt_min_dist.csv` | 재현 CSV 3종 |
| `results/sha256_manifest.txt` | 패키지 전 파일 SHA-256 (`.git`·manifest 제외) |
| `figures/fig1_code_matrix_33of33.{png,pdf}`, `fig2_apo_vs_dna_15models.{png,pdf}`, `fig3_clash_ranking_pos4_slip.{png,pdf}` | 300 dpi 그림 3장 |
| `inputs/` | 실행 3종 JSON, `CONJ135_inputs_metadata.json`, `CONJ135_sequences.fasta`, `EXECUTION_STATUS.json`, `README_inputs.md`; `inputs/not_executed/` 미실행 3종 |
| `docs/phase1-audit-2026-12-28.md` | Phase 1 감사 보고서 |
| `data/phase1/` | Phase 1 기계판독 스냅샷 8종 (families, hits, validation, prior audit, summary 등) |
| `scripts/` | 재현 스크립트 7종 + `README.md` |

---

## 5. 재현 방법

```bash
cd publish/conj135-helitron-15aa-audit
python3 scripts/01_analyze_af3_15models.py --af3-root ../../research/conjecture-135
python3 scripts/02_make_fig1_code_matrix.py
python3 scripts/03_make_fig2_apo_vs_dna.py
python3 scripts/04_make_fig3_clash_ranking_pos4_slip.py
CONJ135_UPDATE_TS="2026-12-28 17:55 KST" python3 scripts/05_write_manuscript_md.py
CONJ135_UPDATE_TS="2026-12-28 17:55 KST" python3 scripts/06_build_ko_pdf.py
python3 scripts/07_verify_package.py --write-manifest
```

- `01_analyze_af3_15models.py`는 `research/conjecture-135/af3_{native_native,native_GCexchanged,native_apo}` 원시 출력(`summary_confidences_*.json`, `full_data_*.json`, `model_*.cif`, `job_request.json`)을 직접 파싱·검증한다(템플릿 `_ma_template` 0, 체인 서열·토큰·원자 수 assert, 요약↔PAE 교차 확인, Phase 1 33/33 스냅샷 재유도).
- 스크립트·수치·문서의 `업데이트` 시각은 `CONJ135_UPDATE_TS` 환경변수(기본 `2026-12-28 17:55 KST`)로 일괄 지정한다.

---

## 6. 검증·QA

`scripts/07_verify_package.py`가 패키지 무결성을 검사한다: 필수 파일, 그림 3장(300 dpi PNG + PDF), `results/verified_numbers.json` 내부 일관성(15모델·3조건·`_ma_template` 0·`templates/` 0·체인 검증 15/15·clash 15/15 has_clash=0 vs 10/10 <2.0 Å·143쌍·53쌍 <1.5 Å·ranking 역전·Phase 1 33/33·비교 31지표), `results/sha256_manifest.txt` 전 파일 일치, PDF 페이지·스탬프·여백·글리프·금지 문자열, 텍스트 파일의 금지 문자열·시크릿 패턴 0건, git 상태(단일 커밋, 작업 트리 clean).

---

## 7. 인용·참고

- **이 프리프린트 (v1.0.0):** Gilboda (@gilboda1), Ph.D. — *Independent computational audit of Claude Conjecture #135 — Erebia disa Helitron 15-aa repeat code: a three-condition, 15-model AlphaFold 3 template-free test of native vs G/C-exchanged 5′ repeat dsDNA against an apo baseline*, Version 1.0.0, 2026-12-28, Zenodo record [25711857](https://zenodo.org/records/25711857), Version DOI [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857), Concept DOI [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856); GitHub Release `v1.0.0` (id 500604461).
- **동반 방법론 프리프린트 (같은 저자):** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162).
- Claude Conjecture #135: <https://conjectures.claude.com/genome-gazing/135> (Version 2, 2026-12-17T16:20:17Z).
- Phase 1 감사 보고서: `docs/phase1-audit-2026-12-28.md`.

---

**업데이트: 2026-12-28 18:20 KST** · v1.0.0 공개 프리프린트 (Version DOI 10.5281/zenodo.25711857; Concept DOI 10.5281/zenodo.25711856) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
