# #135 *Erebia disa* Helitron 15-aa 반복 코드 — AlphaFold Server v3 입력 6종 (실행 3종 · 미실행 3종)

> **업데이트: 2026-12-28 17:55 KST**
> 작성: Gilboda (@gilboda1), Ph.D. · 로컬 preprint 패키지(`publish/conj135-helitron-15aa-audit/`) · **실행 3종(각 5모델, 15모델) · 미실행 3종(NOT EXECUTED)**

## 무엇이 들어 있나

이 폴더의 JSON 6종은 Phase 1에서 생성·검증한 AlphaFold Server v3 입력이다(`data/phase1/inputs_validation.json`: 6/6 유효, 오류 0). 그중 **3종만 실제로 제출·실행**했고(각 5모델, 15모델; `results/verified_numbers.json → input_checks`), 나머지 3종은 **미실행**으로 `inputs/not_executed/`에 분리해 두었다(`inputs/EXECUTION_STATUS.json`). 전부 `useStructureTemplate: false`, `dialect: alphafoldserver`, `version: 3`, 모델 seed 1개씩 고유하다.

### 실행 3종 (이 패키지의 Phase 2 데이터)

| # | 파일 | seed | 작업 이름(`name`) | 체인 → 토큰 | 설계 |
| :-: | --- | ---: | --- | --- | --- |
| N | `af3_135_native_array_native_dsDNA.json` | 135001 | `CONJ135_native_array_native_dsDNA` | 단백질 75 + DNA 40 + 40 → **155** | FamA_1 75-aa 배열 + **native** 5′ 반복 dsDNA (3번째 염기 `GGCGC` = 코드 예측) — 본실험 |
| G | `af3_135_native_array_GCexchanged_dsDNA.json` | 135002 | `CONJ135_native_array_GCexchanged_dsDNA` | 75 + 40 + 40 → **155** | 같은 배열 + **G/C 교환** dsDNA (3번째 염기 `CCGCG` ≠ 코드) — 조성·구조 동일 염기 대조 |
| A | `af3_135_native_array_apo.json` | 135006 | `CONJ135_native_array_apo` | 75 → **75** | 같은 배열 단독 (apo) — 기저선 |

### 미실행 3종 (`inputs/not_executed/` — NOT EXECUTED)

| seed | 파일 | 체인 → 토큰 | 설계 | 상태 |
| ---: | --- | --- | --- | --- |
| 135003 | `not_executed/af3_135_reversed_array_native_dsDNA.json` | 155 | 배열 역순(U5→U1) + native dsDNA (예측 `CGCGG` vs 관측 `GGCGC` → 3/5) | **NOT EXECUTED** |
| 135004 | `not_executed/af3_135_unitswap_array_native_dsDNA.json` | 155 | unit-swap 순열 `[U2,U1,U4,U3,U5]`(조성 100% 동일) + native dsDNA (예측 `GCGCG` → 1/5) | **NOT EXECUTED** |
| 135005 | `not_executed/af3_135_HNmutant_array_native_dsDNA.json` | 155 | His↔Asn 전량 치환 배열(pos4 `H N H N N`) + native dsDNA (예측 `CCGCG` → 0/5 = 135002와 상보) | **NOT EXECUTED** |

## 핵심 서열

- **단백질 75 aa (FamA_1; *E. disa* GCA_964271725.1; ORF `OZ186320.1|-|2|5650704|5651738`)** — 5 × 15-aa units:
  `PQSNRKAVQQYTAAH` (U1, pos4 N) · `PQVHQEAVQRYTVTH` (U2, pos4 H) · `PQVNQEAVQRYTAAH` (U3, pos4 N) · `PEIHRQAAFRYQHMH` (U4, pos4 H) · `PQVHRECVSRYSKTH` (U5, pos4 H)
  = `PQSNRKAVQQYTAAHPQVHQEAVQRYTVTHPQVNQEAVQRYTAAHPEIHRQAAFRYQHMHPQVHRECVSRYSKTH`
- **native dsDNA 40 bp**: top 5′→3′ `GCTGCTCGTG` + `CTGACTGACTCACTGACTCA` + `TTGATCACCT` = `GCTGCTCGTGCTGACTGACTCACTGACTCATTGATCACCT`; bottom = `AGGTGATCAATGAGTCAGTGAGTCAGTCAGCACGAGCAGC` (reverse complement).
- **G/C 교환 dsDNA 40 bp**: top `GCTGCTCGTG` + `CTCACTCACTGACTCACTGA` + `TTGATCACCT` = `GCTGCTCGTGCTCACTCACTGACTCACTGATTGATCACCT`; bottom = `AGGTGATCAATCAGTGAGTCAGTGAGTGAGCACGAGCAGC`.
- 세 번째 염기(top 좌표 13, 17, 21, 25, 29): native `GGCGC`, G/C 교환 `CCGCG`. 코드 규칙(마지막 unit ↔ 첫 repeat; H→G, N→C, position 7 Thr인 N→G)의 예측은 U1..U5 순 `CGCGG` = 5′→3′ `GGCGC`.
- `CONJ135_sequences.fasta`: 단백질·역순·unit-swap·H↔N 배열 4개 + dsDNA top 2개 (6 레코드). `CONJ135_inputs_metadata.json`: 6작업 메타·좌표·서열.

## 형식·주의

- top-level 1-element list · `dialect: "alphafoldserver"` · `version: 3` · `name`은 `[A-Za-z0-9_]+` · `modelSeeds` 문자열 1개 · DNA는 `ACGT`만 · 전부 `useStructureTemplate: false`.
- **출력 체인 순서(실행 3작업):** 제출 순서 그대로 **A = 단백질(75 aa), B = DNA top(40 nt), C = DNA bottom(40 nt)**; apo는 A만. AF3 체인 재배치 없음(모델별 mmCIF 서열·토큰 수로 검증).
- **AlphaFold Server 출력(mmCIF, full-data JSON, PAE 행렬, MSA)은 약관상 재배포하지 않는다**(`../terms_of_use.md`). 파생 수치는 `../results/verified_numbers.json`에 있다.
- 미실행 3종은 이 감사의 모델 수(15)에 포함되지 않는다.
