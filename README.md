# #135 *Erebia disa* Helitron 15-aa 반복 코드 — 독립 컴퓨테이션 프리프린트 패키지: native vs G/C 교환 5′ 반복 dsDNA + apo, AF3 3조건 15모델 (template-free) + v1.2.0 Cross-engine sensitivity analysis (Boltz-2 Scientific 5 vs 5) (v1.2.0 로컬 개정판 — 독립 통계감사·용어 교정·Boltz-2 교차엔진 민감도; v1.0.0 공개 프리프린트 Zenodo Version DOI 10.5281/zenodo.25711857; Concept DOI 10.5281/zenodo.25711856)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25711857-brightgreen.svg)](https://doi.org/10.5281/zenodo.25711857)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25711856-blue.svg)](https://doi.org/10.5281/zenodo.25711856)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-29 10:00 KST** · **Version 1.2.0 — 로컬 개정판(미배포; 새 Release/tag/Zenodo/DOI 없음)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 공개 records DOI: [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857)** (Version DOI) · **Concept DOI: [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856)** (v1.0.0 기준; v1.1.0·v1.2.0은 로컬 개정판)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** **v1.2.0** 로컬 개정판(v1.1.0 독립 통계감사 + 피어리뷰 Major Revision 용어·통계 표준 + **v1.2.0 보충자료 절 `Cross-engine sensitivity analysis` — Boltz-2 Scientific 5 vs 5**; **원격 미배포** — push/Release/tag/Zenodo/DOI 없음). **업데이트 이력**: v1.0.0 (2026-12-28 18:20 KST, 공개) → v1.1.0 (2026-12-28 22:00 KST, 로컬) → **v1.2.0 (업데이트: 2026-12-29 10:00 KST, 로컬)**. v1.0.0 공개 기록: GitHub [jacobach5025-blip/conj135-helitron-15aa-audit](https://github.com/jacobach5025-blip/conj135-helitron-15aa-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj135-helitron-15aa-audit/releases/tag/v1.0.0) (id 500604461) · Zenodo record [25711857](https://zenodo.org/records/25711857) (v1.0.0). **동반 방법론 프리프린트: [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162)**
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음 · Boltz-2 출력(`data/boltz2/`)은 MIT 라이선스 코드(boltz-community 2.10.12)의 예측으로 경량 원시 파일만 수록
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) (20쪽) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`results/verified_numbers.json`](results/verified_numbers.json) (v1.0.0 AF3 빌드, 동결) · [`results/independent_audit_v1_1_0.json`](results/independent_audit_v1_1_0.json) (v1.1.0 독립 감사) · [`results/boltz2_sensitivity_v1_2_0.json`](results/boltz2_sensitivity_v1_2_0.json) + `.csv` (v1.2.0 Boltz-2 교차엔진 민감도)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed. Boltz-2 outputs in `data/boltz2/` are predictions of the Boltz-2 model (boltz-community 2.10.12, MIT-licensed code), stored as reduced confidence/PAE/pLDDT matrices and gzipped PDB coordinates only (no MSAs, logs or processed caches).

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**Claude Conjecture #135** (*Some insect Helitron transposases may recognize their transposon’s 5′ end through a modular code*, Version 2, 2026-12-17T16:20:17Z, <https://conjectures.claude.com/genome-gazing/135>, status conjecture/Open, `content_sha256 9bfca3e5…c69c95`, 32,442 B)에 대한 **독립 컴퓨테이션 감사**다. 원문은 15-aa 반복 단위의 네 번째 잔기(His/Asn)와 4-bp 반복의 세 번째 염기(G/C) 사이의 모듈러 코드(마지막 unit ↔ 첫 repeat; His→G, Asn→C; position 7 Thr인 Asn→G)를 제안하고, ESMFold2로 자연 배열 10개를 역순·G/C 교환 대조와 함께 모델링했다고 적으나 결과 수치는 보고하지 않았다.

1. **Phase 1 — 공개 기록 재검증** (`docs/phase1-audit-2026-12-28.md`, 기계판독 스냅샷 `data/phase1/`): *Erebia disa* GCA_964271725.1 (584.06 Mb, 주석 0)에서 6-frame ORF 330,957개 → Pfam **PF14214 `Helitron_like_N`** hmmsearch **81 hit** → **P-앵커 15-aa 배열 보유 ORF 14개**(원시 후보 16 − 비-P-앵커 3-unit 2개; §2.6) → **5 family · 7좌표**에서 5′ 4-bp 반복 배열 실측. 규칙(마지막 unit ↔ 첫 repeat)으로 **33/33 잔기(100%) 일치**, 동일 사본 9자리(27.3%) 중복 제거 후 **24/24 (5 family)** (대표 FamA_1: units `PQSNRKAVQQYTAAH` … `PQVHRECVSRYSKTH`, pos4 `N,H,N,H,H` ↔ 반복 `CTGACTGACTCACTGACTCA`, 3번째 염기 `G,G,C,G,C`). 독립 통계감사(2026-12-28): `n_eff` 21.35 / 7.51 / 4.56 / 1.56–2.34; Thr7 예외 적용 0건·미검증; 단순 G/C 우연설은 조건부 기각이나 길이·G 개수별 전체 배열 교환 `p=0.25`로 **공동유전 배제 실패**. 원문 컨센서스 코어 `VKKYQQKH`는 축자 0건(완화 6-frame 정규식 *E. disa* 35 / *Bupalus piniaria* 31 hit, ≥9/15 0건; *B. piniaria* 반복 일치는 미입증 — 회문·17/33 vs 26/33, §2.6). 2026-12-28 공개 인덱스 검색에서 선행 독립 감사 **0팀**(범위 한정; 우선권 주장 아님; GitHub code 401·OpenAlex q2–q4 429 기록만). 템플릿 순환성 없음(*E. disa* UniProt 0·AFDB 0; PDB 7LCC는 110–1495만 모델, N-말단 1–109 미해상; STPR 5D23/5D2Q/5D2S는 23-aa 모양 판독 선례).
2. **Phase 2 — AF3 3조건 × 5모델 = 15모델, 전부 `useStructureTemplate: false`**:

| 키 | 조건 | seed | 입력 체인 → 출력 체인 (mmCIF 검증) | 토큰 |
| :-: | --- | ---: | --- | ---: |
| **N** | FamA_1 75-aa 배열 + **native** 5′ 반복 dsDNA (3번째 `GGCGC` = 코드) | 135001 | 단백질 + DNA top + DNA bottom → **A=단백질(75 aa) · B=DNA top(40 nt) · C=DNA bottom(40 nt)** | 155 |
| **G** | 같은 배열 + **G/C 교환** dsDNA (3번째 `CCGCG` ≠ 코드) | 135002 | **A · B · C** (동일, 재배치 없음) | 155 |
| **A** | 같은 배열 단독 (apo) | 135006 | 단백질 → **A=단백질(75 aa)** | 75 |

- **템플릿-프리 검증:** `useStructureTemplate: false` 3/3 — **추론 시 템플릿 차단(MSA·학습 기억은 유지)**; 출력 폴더 3개 모두 `templates/` 없음; **15/15 mmCIF에서 `_ma_template` 행 0**. **단일 seed 의사반복**(조건당 5 diffusion samples = 실질 `n=1/조건`, 조건·seed 효과 미분리)이므로 아래 5/5·15/15·0/31 표기는 모두 탐색적 기술통계다.
- **체인 검증(모델별 assert):** A = 75-aa FamA_1 배열(CA 서열); B = 제출 dna_top 40-nt(P 서열); C = dna_bottom 40-nt(P 서열); 토큰 수 A=75·B=40·C=40(DNA)/A=75(apo); 원자 수 A=628. **AF3 체인 재배치 없음**(제출 순서 그대로).
- **DNA 이중가닥 확인:** 10/10 DNA 모델에서 **40/40 Watson–Crick 염기쌍** (B–C ipTM 0.31–0.36, PAE 최소 B→C 1.5–1.8 Å).
- **미실행 3종:** `inputs/not_executed/`에 **NOT EXECUTED**로 분리 — reversed(135003), unit-swap(135004), H↔N mutant(135005). 이 패키지의 모델 수(15)에 포함되지 않음(`inputs/EXECUTION_STATUS.json`).
- **모든 지표는 원시 출력에서 코드로 재계산** → `results/verified_numbers.json` + CSV 3종 + `results/sha256_manifest.txt`.

**주장하지 않는 것:** 코드의 반증; 33/33 상관의 인과성(공동유전 가능); 염기 특이적 판독; 습식 결합; 미실행 대조·전장 transposase에 대한 결론; 원문 전 게놈 통계(90/156 등)의 재현; 우선권. → `MANUSCRIPT.md` §4–5, `NOTICE.md` §4.

---

## 2. 핵심 결과 (3조건 × 5모델 = 15모델, 전부 template-free)

### 2.1 apo 대비 DNA 연관 예측 구조 변화 — Cα pLDDT +8.4 / +9.7, 단백질 내 PAE −13.6 Å (탐색적 기술통계)

| 지표 (5모델 범위) | **N** native dsDNA | **G** G/C 교환 dsDNA | **A** apo | Δ vs apo (평균, N / G) |
| --- | ---: | ---: | ---: | ---: |
| **단백질 Cα pLDDT** | **72.41–74.52** | **74.14–75.25** | 64.72–65.36 | **+8.44 / +9.72** |
| 단백질 all-atom pLDDT | 67.49–69.41 | 68.99–70.02 | 60.37–60.88 | +7.82 / +8.95 |
| **단백질 내 PAE 중앙값 (Å)** | **6.9–7.2** | **6.9–7.3** | 19.6–21.4 | **−13.64 / −13.56** |
| pTM | 0.31–0.32 | 0.31–0.32 | 0.25–0.27 | +0.060 / +0.058 |
| ranking_score | 0.28–0.40 | 0.30–0.37 | 0.26–0.45 | −0.004 / −0.018 |

- **단일 seed 의사반복:** 조건당 seed 1개(조건당 5 diffusion samples = 실질 `n=1/조건`, 조건·seed 효과 미분리). 두 dsDNA 조건 모두 5모델에서 apo 대비 **DNA 연관 예측 구조 변화**(예측 신뢰도 상승 — pLDDT Cα/all·PAE 중앙값·pTM에서 표본 수준 5-vs-5 분리, 탐색적 기술통계 exploratory descriptive separation; 교환가능성 가정 시 정확 순열확률 단측 1/252)를 보인다. 확증적 유의성 주장은 하지 않는다.

### 2.2 native vs G/C 교환 — 31개 지표 중 완전 분리 0개 (염기 특이 판독 비분리; 탐색적 기술통계)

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

- **비교한 31개 지표 중 완전 5-vs-5 분리는 0개(탐색적 기술통계)** — 모든 범위가 겹친다. G/C 교환의 평균 Cα pLDDT가 오히려 약간 높고(74.82 vs 73.55; native 우세 2/25 교차쌍), 접촉 <4 Å 평균은 native가 더 많다(432 vs 291). 염기 특이 판독의 신호는 없고, 단백질–DNA 계면 예측 신뢰도(ipTM)는 두 조건 모두 0.06–0.08로 낮다.

### 2.3 pos4(His/Asn) 접촉 미끄러짐 지도 — canonical register 0/10 모델

- pos4 잔기(4 N, 19 H, 34 N, 49 H, 64 H)마다 측쇄–염기 최근접 염기를 top-strand 좌표로 사상. canonical 정렬: 4↔top 29, 19↔25, 34↔21, 49↔17, 64↔13.
- **canonical register 재현 모델 0/10**; canonical 3번째 염기 접촉(<4 Å) **2/50** 쌍(native m2 N4 2.92 Å, G/C 교환 m4 N34 3.82 Å); top-strand 기준 코드 일치 **1/50**(native m2 N4); 접촉 염기 기준 **2/50**(native m2 N4 + G/C 교환 m4 N34, 반대 가닥).
- register는 canonical 대비 **0–20 nt** 미끄러지고 극성이 뒤집힌다(평행 5 / 역평행 5 모델; native 역평행 4+평행 1, G/C 교환 역평행 1+평행 4). 한 모델 안에서도 잔기마다 접촉 염기가 다르다. → `figures/fig3_clash_ranking_pos4_slip.png`, `results/pos4_contact_slip_map.csv`.

### 2.4 `has_clash = 0.0`(전역 충돌 플래그) vs 2.0 Å 미만 국소 중첩 — 전역 충돌 플래그 임계치 이하의 국소 중첩(DNA 10/10 모델)

| 조건 | has_clash = 0 | 최소 거리 <2.0 Å 모델 | <1.5 Å 모델 | 겹침 <2 Å 쌍(합) | <1.5 Å 쌍(합) | 최소 거리 (Å) | 모델당 쌍 |
| --- | :-: | :-: | :-: | :-: | :-: | --- | :-: |
| N native | 5/5 | 5/5 | 5/5 | 121 | 48 | 0.38–1.35 | 2–54 |
| G G/C 교환 | 5/5 | 5/5 | 4/5 | 22 | 5 | 1.33–1.51 | 2–10 |
| A apo (DNA 없음) | 5/5 | — | — | — | — | — | — |
| **합계** | **15/15** | **10/10 DNA** | **9/10 DNA** | **143** | **53** | **0.38** | 2–54 |

- 겹침 다발 잔기: res 56 (25쌍), res 64 (17쌍), res 54 (16쌍), res 53 (15쌍), res 68 (15쌍), res 52 (13쌍), res 11 (8쌍), res 55 (6쌍). 예: native m0 TYR71 CE2–C23 DT OP2 0.90 Å; native m1 HIS19 NE2–C19 DT C7 1.26 Å; native m2 ALA53 CA–C20 DG 0.53 Å; 최소 native m3 0.38 Å.
- **`has_clash` 공식 정의:** AF3 `has_clash`는 **전역 충돌 플래그**로, 한 체인의 잔기 50% 초과 또는 100개 초과 충돌 원자를 기준으로 한다. 15/15 모델의 `0.0`은 이 전역 임계치를 넘지 않았다는 뜻일 뿐이며, 위 2.0 Å 미만 **국소 중첩(전역 충돌 플래그 임계치 이하)**을 배제하지 못한다.

### 2.5 `ranking_score` 역전 — 순위–계면 지표 불일치(알고리즘 결함 아님)

| 조건 | m0 | m1 | m2 | m3 | m4 | 최고 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **apo** | **0.45** | 0.42 | 0.32 | 0.30 | 0.26 | **0.45** |
| native | 0.40 | 0.36 | 0.35 | 0.34 | 0.28 | 0.40 |
| G/C 교환 | 0.37 | 0.35 | 0.33 | 0.31 | 0.30 | 0.37 |

- 15모델 전체 1위는 **DNA 없는 apo m0(0.45)** — apo m0가 DNA 복합체 10/10개를 앞선다. 공식 산식 `ranking_score = 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`에서 apo는 pTM·fraction_disordered가 높아 생기는 **예상된 순위–계면 지표 불일치**(알고리즘 결함 아님)다. ranking 기반 선택은 리간드 없는 모델을 고른다.

### 2.6 독립 통계감사(2026-12-28) — 공통조상·과적합·우연 확률·교차종

2026-12-28 독립 수리·통계 감사(GitHub v1.0.0 JSON 6종 재계산; `results/independent_audit_v1_1_0.json`)의 검증 수치.

- **패밀리·좌표:** 5 family · 7좌표 — A(2, `GGCGC`), B(2, `GGCG`), C(1, `GCGCC`), G(1, `GCCGC`), F(1, `CCGGG`). A·B 사본은 단백질·DNA 배열이 완전 동일.
- **중복 제거:** 처음 33/33 → 동일 사본 9자리(27.3%) 중복 제거 후 **24/24 (5 family)** 병기.
- **`n_eff` 민감도:** 동일 사본만 완전상관 **21.35** · family 내 추가 상관 0.5 **7.51** · family=1사건 **4.56** · 공통 진화 가지 반영 **1.56–2.34** (실제 계통 독립 사건 수는 현 자료로 확정 불가).
- **Thr7 예외 규칙(`Asn→G`) 과적합 감사:** 실제 적용 사례 **0건**(*E. disa* 33단위) · **0건**(*B. piniaria* 115단위) → 예외 삭제해도 33/33 유지(예외 규칙 자체는 미검증). G/C 개수 고정 조건부 사후 탐색 보정 p: 기본 규칙 **0.000025** · Thr7 예외 선택 **0.000025** · 다른 14위치×20잔기 예외 **0.000025** · 모든 이진 대응표 **0.000075** · 양방향 정렬 **0.000150** · 양방향+전체 공통 이동 **0.002000**.
- **우연 확률(완전 일치):** 독립 33회 이진 `1/8,589,934,592` · 7좌표 G/C 고정 `1/1,600,000` · 중복 제거+G/C 고정 `1/40,000` · 4-bp 모티프 배경 고정 `1/5,760` · 패밀리별 독립 원형 이동 `1/2,500` · 공통 원형 이동 `1/20` · 길이별 패밀리 전체 배열 교환 `1/24` · **길이·G 개수별 전체 배열 교환(A↔F, C↔G, B 고정 → 4가지) `1/4` (`p=0.25`)**.
- **역순·이동 대조:** 원래 방향 **33/33 (24/24)** · 역순 **15/33 (10/24)** · 좌 1칸 **11/33 (8/24)** · 우 1칸 **11/33 (8/24)**.
- **판정:** 단순 G/C 우연설은 조건부 기각·위치 특이 순서 대응은 강하나 **공동유전 가설 배제에는 통계적 검정력 부족(`p=0.25`)**.
- ***B. piniaria* 교차종 재현성 미입증:** 대표 7/10 — 예측 `CCGGGGGGCC`가 **회문(palindrome)** → 역순도 7/10, 원형 이동 최고 9/10, G/C 고정 정확검정 p=0.2619, 원형 이동 p=0.3000. 18개 ORF 중 동일 길이 중복 제거 5 ORF 합산: 제안 코드 **17/33** < 역순 **19/33** < **무조건 G 예측 26/33**(조성 기반 무작위 기대 15.5/33, 합산 조건부 p=0.4107). 원 가설의 별도 장독해 14/17 결과는 별도 자료로 구분.
- **재현성 잡음 해소:** 초기 `GCA_964271725.1_array_loci_analysis.json` 16 ORF vs 보고서 14 ORF = 비-P-앵커 3-unit 후보 2개(`OZ186311.1|+|2|2479737|2481458`, `OZ186327.1|+|1|2025496|2027419`) 제외(14 = 최종 7좌표 + 미확정 7배열). 초기 엄격 `CT[GC]A` 목록과 최종 DNA 전체 일치 **4/7**(FamA_1, FamA_2, FamB_1, FamB_2); FamC·FamG·FamF는 `TTCA`/`GTCA`로 부분만 포착. 최종 7좌표 단위 절단 모두 초기 offset 절단과 다름(+5/+7/−5 aa, FamC 4-unit 절단). 원시 JSON 변조 없음 — `docs/phase1-audit-2026-12-28.md` §10 부록.
- **권고 결론(원문 유지):** “*E. disa에서 관찰된 완전한 서열 대응은 단순 염기 조성에 따른 무작위 기대를 크게 초과하였다. 그러나 패밀리 수준의 계통적 비독립성과 제한된 교차종 재현성으로 인해 직접적인 분자 인식 기전은 확정되지 않았다.*”

### 2.7 그림 4장 (300 dpi PNG + PDF)

- **그림 1** `figures/fig1_code_matrix_33of33.png` — Phase 1 33/33 코드 매트릭스(5 family·7좌표), 반복 배열과 세 번째 염기, 게놈 스캔 퍼널(330,957 ORF → 81 PF14214 → 14 배열 ORF → 7좌표 → 33/33), 검증 요약(선행 감사 0·템플릿 순환성 0·*B. piniaria* 부분).
- **그림 2** `figures/fig2_apo_vs_dna_15models.png` — apo vs native vs G/C 교환 15모델: Cα pLDDT, 단백질 내 PAE 중앙값, pTM, chain-pair ipTM, PAE A→가닥, DNA pLDDT.
- **그림 3** `figures/fig3_clash_ranking_pos4_slip.png` — 전역 `has_clash` 플래그 vs 임계치 이하 국소 중첩, `ranking_score` 역전, pos4 접촉 미끄러짐 지도 (그림 파일은 v1.0.0 동결).
- **그림 4 (v1.2.0)** `figures/fig_boltz2_sensitivity.png` — Cross-engine sensitivity analysis: (A) AF3 vs Boltz-2 가닥평균 pair-ipTM과 중첩 임계값, (B) 평균 PAE(A행 블록), (C) PAE 최소 두 정의, (D) `<2.0 Å` 중원자 접촉(AF3 10/10·143쌍 vs Boltz-2 0/10·0쌍; `use_potentials=True` 조건).

### 2.8 **Cross-engine sensitivity analysis (v1.2.0 보충자료) — Boltz-2 Scientific 5 vs 5 (탐색적 기술통계; 추론적 p값 없음)**

AF3 감사(§2.1–2.5)와 같은 세 서열(75-aa FamA_1 배열 + 40-bp native 또는 G/C 교환 dsDNA)을 두 번째 엔진 **Boltz-2**(boltz-community 2.10.12; boltz2nb 2.1.4; Colab Tesla T4)로 돌린 결과다. **독립적인 구조 검증이 아니라 엔진 선택의 민감도 분석**이다. 모든 수치는 `data/boltz2/`의 경량 원시 출력에서 `scripts/analyze_boltz2_sensitivity.py`로 직접 재검산해 `results/boltz2_sensitivity_v1_2_0.json`·`.csv`에 기록했다.

**실행·조건 (반드시 병기):** Boltz-2 Scientific 프리셋 — `diffusion_samples=5`, `recycling_steps=5`, `sampling_steps=200`, `step_scale=1.638`(Boltz-2 기본 1.5와 다름), `max_msa_seqs=8192`, `subsample_msa=True`(1024), `msa_pairing_strategy=greedy`, `write_full_pae=True`, `--use_msa_server`, **`use_potentials=True`**; `--seed` 미설정; 템플릿 없음. **DNA 서열당 1회 실행(5 vs 5 모델).** `--use_msa_server`가 단일서열 입력에서 **query 서열만 반환**(MSA CSV에 동일 query 행 2개 = 고유 서열 1개; **query-only 단일서열 MSA**). **모델 m0–m4는 `confidence_score` 내림차순 정렬**(두 조건 모두 단조 비증가 확인) — 모델 번호는 신뢰도 순위이며 조건 간 대응표본이 아니므로 대응표본 비교·**추론적 p값 없음**. **Boltz-2 apo 실행은 없다.** 초기 1-샘플 탐색 실행(`recycling_steps=3`, `diffusion_samples=1`, `use_potentials=False`; native 1 + G/C 교환 2회)은 `data/boltz2/exploratory_1samp/`에 기록만 하고 비교에서 제외.

**방향 인덱싱 검증 (원시 배열 + Boltz-community v2.10.12 소스):** 같은 JSON 안에서 `pair_chains_iptm`과 `pair_chains_pae`의 인덱스 관습이 **서로 반대**다. `compute_ptms`의 마스크는 `(asym_id[:, None, :] == idx1)`[열] × `(asym_id[:, :, None] == idx2)`[행]이므로 **`pair_chains_iptm[0][1]` = B행 × A열 = DNA 사슬 B 프레임에서 채점한 단백질 A의 iPTM**; `compute_pae_summaries`는 `(asym_id.unsqueeze(-1) == idx1)`[행] × `(asym_id.unsqueeze(-2) == idx2)`[열]이므로 **`pair_chains_pae[0][1]` = A행 × B열 = 단백질 A에 정렬해 채점한 DNA B의 접촉가중 평균 PAE**(통상적 A→B 방향). 원시 `pae_*.npz` 재검산: `tm_function`과 같은 d0=4.6387로 계산한 순서형 iPTM 근사값이 B/C행×A열에서 더 큰 것이 **10/10 모델**에서 `pair_chains_iptm[0][1] > [1][0]`·`[0][2] > [2][0]`와 같은 순서이며, 구조 기반 접촉 프록시(<8 Å) 접촉가중 평균 PAE가 A행 블록과 **10/10 모델**에서 일치한다(직접 배정 평균 |Δ| 0.21 Å vs 전치 배정 1.03 Å).

| 지표 (같은 정의로 재계산) | **AF3 native** | **AF3 G/C 교환** | **Boltz-2 native** | **Boltz-2 G/C 교환** |
| --- | ---: | ---: | ---: | ---: |
| 가닥평균 pair-ipTM 중앙값 | 0.070 | 0.070 | **0.594** | **0.803** |
| 평균 PAE (A행 블록, Å) | 25.37 | 25.94 | **14.29** | **7.38** |
| PAE 최소① 가닥별 최솟값 평균 (Å) | 13.40 | 13.70 | **7.205** | **3.155** |
| PAE 최소② A행 블록 전역 최솟값 (Å) | 13.2 | 13.6 | **7.09** | **3.06** |
| Cα pLDDT 중앙값 | 73.91 | 74.89 | 41.1 | 44.4 |
| `<2.0 Å` 접촉 모델 / 쌍 | 5/5 · 121쌍 | 5/5 · 22쌍 | **0/5 · 0쌍** | **0/5 · 0쌍** |
| 최소 중원자 거리 범위 (Å) | 0.38–1.35 | 1.33–1.51 | 2.41–2.44 | 2.40–2.44 |

- **Boltz-2 요약(5모델 중앙값, 범위):** 가닥평균 pair-ipTM(`pair_chains_iptm[0][1]`·`[0][2]` 평균 — DNA B/C 프레임에서 채점한 단백질 A) native **0.594** (0.521–0.835) vs G/C 교환 **0.803** (0.765–0.841); 평균 PAE(A행 블록 `pae[A→B]`·`pae[A→C]` 평균) **14.29** (6.67–16.43) vs **7.38** (6.40–8.31) Å; PAE 최소 ① **7.205 vs 3.155 Å**, ② **7.09 vs 3.06 Å**(4블록 합집합은 7.09 vs 3.01 Å); Cα pLDDT **41.1** (39.5–44.7) vs **44.4** (43.5–45.0); `confidence_score` 0.617 vs 0.655; 2.0–3.5 Å 접촉 110 vs 107; <4.0 Å 쌍 243 vs 246. 반대 방향(`[1][0]`·`[2][0]`) 중앙값은 0.467 vs 0.671(CSV/JSON에 양쪽 기록).
- **분포 중첩·중첩 임계값:** 정렬된 가닥평균 pair-ipTM(3자리 표기) native 0.820, 0.835, 0.594, 0.588, 0.521; G/C 교환 0.841, 0.810, 0.803, 0.784, 0.765. **native 표본 2개(m0 0.8199, m1 0.8349)가 G/C 교환 범위에 들어온다.** 중첩 임계값별 개수(3자리 표기값): **≥0.75 2/5 vs 5/5 · ≥0.80 2/5 vs 3/5 · ≥0.82 2/5 vs 1/5(순서 역전)**; 비반올림 0.81986으로 판정하면 ≥0.82는 1/5 vs 1/5(동률), 두 가닥 값의 모델별 최댓값을 쓰면 2/5 vs 1/5. 중앙값 차이는 주로 native의 낮은 점수 표본 3개(m2–m4)에서 나온다 — 한 실행의 **신뢰도 점수 이질성**으로만 기술한다.
- **`<2.0 Å` 중원자 접촉:** Boltz-2 **0/10 모델·0쌍**, 최소 **2.40–2.44 Å** (vs AF3 10/10 모델·143쌍, 53쌍 <1.5 Å, 최소 0.38 Å). **`use_potentials=True` 추론 개입 조건이므로 두 엔진의 순수 정확도 비교로 해석 금지.**
- **권고 영문 문장(원문 그대로):** *“In one query-only Boltz-2 run per DNA sequence, the G/C-exchanged construct showed a higher median strand-averaged pair-ipTM (0.803 vs 0.594) and lower median mean PAE (7.38 vs 14.29 Å) than the native construct. The score distributions overlapped, with two native samples achieving comparably high interface confidence. These observations do not establish differential binding affinity or base-specific recognition.”*
- **해석 금지(주장하면 안 되는 것):** G/C 교환이 더 선호된다는 입증 · 결합이 더 강하다는 주장 · 결합확률 40% · 자유에너지 상의 안정성 · 두 엔진이 동일한 구조적 결론에 이른다는 주장 · #135 가설에 대한 반박 · 점수 이질성을 물리적 결합 상태로 확대 해석. **이 절은 독립적인 구조 검증이 아닌 엔진 선택의 민감도 분석이다.** 추가 대조 권고(미실행): 독립 random seed 반복(최상), Boltz-2 apo, AT-only(낮음).

---

## 3. 정직한 자기반증·한계 (핵심)

1. **상관이지 인과 아님 — 공동유전 배제 실패** — 33/33은 *E. disa* 7좌표에서 재현되고 중복 제거 후 **24/24(5 family)**; 단순 G/C 우연설은 조건부 기각되나 길이·G 개수별 전체 배열 교환에서 가능한 배정이 4가지뿐이라 **`p = 0.25`**(공동유전을 배제할 통계적 검정력 부족). `n_eff` 민감도 21.35 / 7.51 / 4.56 / 1.56–2.34.
2. **단일 seed(의사반복)** — 조건당 seed 1개(5 diffusion samples = 실질 `n=1/조건`, 조건·seed 효과 미분리); 모든 5-vs-5·15-vs-15·0/31 표기는 **탐색적 기술통계(exploratory descriptive separation)**이며 확증적 유의성 주장 없음.
3. **DNA 연관 예측 구조 변화만 지지** — AF3는 dsDNA와 함께 75-aa 배열의 예측 신뢰도 상승(pLDDT·PAE·pTM)을 보일 뿐, 염기 특이 판독·canonical register·결합을 보이지 않는다; 반증도 아니다.
4. **75-aa 단편·40-bp dsDNA** — 전장 FamA_1 ORF는 1034 aa(FamA_2 1863 aa, PIF1 helicase 포함); 더 긴 DNA/전장은 미시험.
5. **미실행 대조 3종** — reversed·unit-swap·H↔N mutant(135003–135005)는 NOT EXECUTED.
6. **원문 통계 미재현 · *B. piniaria* 교차종 재현성 미입증** — 대표 예측 `CCGGGGGGCC`는 **회문**(원방향=역순 7/10, 원형 이동 최고 9/10, G/C 고정 p=0.2619, 원형 이동 p=0.3000); 동일 길이 중복 제거 5 ORF 합산 제안 코드 **17/33 < 역순 19/33 < 무조건 G 26/33**(조성 기대 15.5/33, 합산 조건부 p=0.4107). 원 가설의 별도 장독해 14/17과 구분.
7. **`has_clash = 0.0`은 겹침 없음이 아님** — 전역 충돌 플래그(체인 50% 초과 또는 100개 초과 충돌 원자) 기준이며, DNA 10/10 모델 <2.0 Å (143쌍, 53쌍 <1.5 Å, 최소 0.38 Å)은 임계치 이하 국소 중첩.
8. **Thr7 예외 규칙 미검증** — 적용 사례 0건(*E. disa* 33단위, *B. piniaria* 115단위); 예외 삭제해도 33/33 유지. 사후 탐색 보정 p 0.000025–0.002000.
9. **선택 편향 크기 미확정** — 초기 `array_loci_analysis.json` 16 ORF vs 보고서 14 P-앵커 ORF(비-P-앵커 3-unit 2개 제외), 초기 CT 목록과 최종 DNA 전체 일치 4/7; 경계 재정렬·반복 정의 변경으로 설명되나 전체 선별 이력 복원 불가.
10. 습식 실험 없음; 동료심사 전; 우선권 아님; AF3 원시 출력 미재배포; **v1.2.0 로컬 개정판(v1.0.0 공개 DOI 10.5281/zenodo.25711857; Concept DOI 10.5281/zenodo.25711856; 새 DOI 없음)**.
11. **Boltz-2 교차엔진 민감도(v1.2.0) 한계** — DNA 서열당 1회 실행·명시적 random seed 없음(확산 표본 5개, m0–m4 신뢰도 순위 — 대응표본 아님; 추론적 p값 없음); query-only 단일서열 MSA(고유 서열 1개); `use_potentials=True`·`step_scale=1.638`(기본 1.5); Boltz-2 apo 없음; 독립 seed 반복 없음; AF3–Boltz-2 `<2.0 Å` 충돌 차이는 potentials 설정이 교란변수; 엔진 간 절대 pLDDT 차이는 크고 AF3 내부 MSA 깊이는 미확인(내보낸 a3m: paired 445행·unpaired 1013행).

---

## 4. 파일 목록

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 원고 v1.2.0 (Abstract·1–7장·§2.6 독립 감사·**§S1 Cross-engine sensitivity analysis**·부록 A–C) |
| `MANUSCRIPT_KO.pdf` | 국문 완결 PDF v1.2.0 (20쪽; 표지·문서정보표·버전 이력·헤더/푸터에 `업데이트: 2026-12-29 10:00 KST`) |
| `NOTICE.md`, `CITATION.cff`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md` | 감사 고지, 인용, 라이선스, AF3 약관 |
| `results/verified_numbers.json` | 단일 파생 수치 파일 (v1.0.0 동결: 15모델 행·범위·평균·비교·Δ·clash·ranking 역전·pos4 미끄러짐·염기쌍·Phase 1 재검증) |
| `results/independent_audit_v1_1_0.json` | v1.1.0 독립 통계감사 수치 (family 좌표·중복 24/24·n_eff·Thr7·우연 확률·대조·*B. piniaria*·16/14·4/7) |
| `results/boltz2_sensitivity_v1_2_0.json` · `.csv` | v1.2.0 Cross-engine sensitivity analysis — Boltz-2 Scientific 5 vs 5 모델별·요약 값, 정의, 방향 인덱싱 검증, AF3 비교, 임계값 분포 |
| `results/af3_15model_table.csv`, `results/pos4_contact_slip_map.csv`, `results/per_residue_plddt_min_dist.csv` | 재현 CSV 3종 |
| `results/sha256_manifest.txt` | 패키지 전 파일 SHA-256 (`.git`·manifest 제외) |
| `figures/fig1_code_matrix_33of33.{png,pdf}`, `fig2_apo_vs_dna_15models.{png,pdf}`, `fig3_clash_ranking_pos4_slip.{png,pdf}`, `fig_boltz2_sensitivity.{png,pdf}` | 300 dpi 그림 4장 (1–3은 v1.0.0 동결, 4는 v1.2.0 추가) |
| `inputs/` | 실행 3종 JSON, `CONJ135_inputs_metadata.json`, `CONJ135_sequences.fasta`, `EXECUTION_STATUS.json`, `README_inputs.md`; `inputs/not_executed/` 미실행 3종 |
| `data/phase1/` | Phase 1 기계판독 스냅샷 8종 (families, hits, validation, prior audit, summary 등) |
| `data/boltz2/` | v1.2.0 경량 원시 Boltz-2 출력 — `sci5/` (5 vs 5: `run_context.json`, `status.json`, `confidence_*.json`, `pae_*.npz`, `plddt_*.npz`, gzipped PDB, query-only MSA CSV) · `exploratory_1samp/` (1-샘플 탐색 3회) · `README.md` |
| `docs/phase1-audit-2026-12-28.md` | Phase 1 감사 보고서 + v1.1.0 부록(16 vs 14 ORF · 4/7 CT 반복 불일치 해소) |
| `scripts/` | 재현 스크립트 9종 + `README.md` (`analyze_boltz2_sensitivity.py`·`08_make_fig4_boltz2_sensitivity.py`는 v1.2.0 추가) |

---

## 5. 재현 방법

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

- `01_analyze_af3_15models.py`는 `research/conjecture-135/af3_{native_native,native_GCexchanged,native_apo}` 원시 출력(`summary_confidences_*.json`, `full_data_*.json`, `model_*.cif`, `job_request.json`)을 직접 파싱·검증한다(템플릿 `_ma_template` 0, 체인 서열·토큰·원자 수 assert, 요약↔PAE 교차 확인, Phase 1 33/33 스냅샷 재유도).
- `analyze_boltz2_sensitivity.py`는 패키지 안의 `data/boltz2/`만으로(외부 의존 없이) Boltz-2 5v5 전 수치를 재계산해 `results/boltz2_sensitivity_v1_2_0.json`·`.csv`를 쓰고, 같은 정의로 AF3 원시 `full_data` PAE 행렬 비교값도 재계산한다(방향 인덱싱·체인 서열·연속성 assert 포함).
- 스크립트·수치·문서의 `업데이트` 시각은 `CONJ135_UPDATE_TS` 환경변수(기본 `2026-12-29 10:00 KST`)로 일괄 지정한다.

---

## 6. 검증·QA

`scripts/07_verify_package.py`가 패키지 무결성을 검사한다: 필수 파일, 그림 4장(300 dpi PNG + PDF), `results/verified_numbers.json` 내부 일관성(15모델·3조건·`_ma_template` 0·`templates/` 0·체인 검증 15/15·clash 15/15 has_clash=0 vs 10/10 <2.0 Å·143쌍·53쌍 <1.5 Å·ranking 역전·Phase 1 33/33·비교 31지표), v1.1.0 감사 구조 재유도, v1.2.0 Boltz-2 수치 일관성(10모델·미디안·임계값·방향 검증 10/10·AF3 비교), `results/sha256_manifest.txt` 전 파일 일치, PDF 페이지·스탬프·여백·글리프·금지 문자열, 텍스트 파일의 금지 문자열·시크릿 패턴 0건, git 상태(단일 커밋, 작업 트리 clean).

---

## 7. 인용·참고

- **이 프리프린트 (v1.0.0):** Gilboda (@gilboda1), Ph.D. — *Independent computational audit of Claude Conjecture #135 — Erebia disa Helitron 15-aa repeat code: a three-condition, 15-model AlphaFold 3 template-free test of native vs G/C-exchanged 5′ repeat dsDNA against an apo baseline*, Version 1.0.0, 2026-12-28, Zenodo record [25711857](https://zenodo.org/records/25711857), Version DOI [10.5281/zenodo.25711857](https://doi.org/10.5281/zenodo.25711857), Concept DOI [10.5281/zenodo.25711856](https://doi.org/10.5281/zenodo.25711856); GitHub Release `v1.0.0` (id 500604461).
- **동반 방법론 프리프린트 (같은 저자):** Gilboda (@gilboda1), Ph.D. — *Independent Computational Auditing of AI-Generated Biological Conjectures: A 13-Preprint Protocol, Failure-Mode Taxonomy, and Corpus*, v1.0.0, 2026-12-28, DOI [10.5281/zenodo.25705162](https://doi.org/10.5281/zenodo.25705162).
- Claude Conjecture #135: <https://conjectures.claude.com/genome-gazing/135> (Version 2, 2026-12-17T16:20:17Z).
- Phase 1 감사 보고서: `docs/phase1-audit-2026-12-28.md`.

---

**업데이트: 2026-12-29 10:00 KST** · v1.2.0 로컬 개정판 (v1.1.0 독립 감사 + v1.2.0 Cross-engine sensitivity analysis; v1.0.0 공개 DOI 10.5281/zenodo.25711857; Concept DOI 10.5281/zenodo.25711856; 새 DOI 없음) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
