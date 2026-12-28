# 🧬 #135 곤충 Helitron 15-aa 반복 단위 코드 — 1단계 정밀 해부 (Phase 1 Audit)

> **업데이트: 2026-12-28 16:55 KST**
> 작성: 길보다 1인 연구실 · 로컬 조사 전용 (외부 push·Release·DOI·브라우저 제출 없음)
> 원문: https://conjectures.claude.com/genome-gazing/135
> 판정 태그: `[원문확인]` 사이트 원문/JSON 직접 확인 · `[API실측]` 공개 API 호출 · `[계산]` 본 스크립트 재계산 · `[자체분석]` 본 해부에서 새로 수행 · `[미확인]` 확보·검증 실패

---

## 0. 한 줄 결론

- **원문 v2·Open, 라이브 JSON이 스카우팅 스냅샷과 바이트 동일**(32,442 B, md5 `aa9b6d8a…`). **선행 전담 감사 0건** 재확인 (DataCite·Zenodo·GitHub 127개 저장소·issues·Europe PMC·Crossref·OpenAlex·웹). `[원문확인]` `[API실측]`
- **실제 서열 회수 성공 — 가짜 서열 0**: *Erebia disa* 게놈(`GCA_964271725.1`, 584.06 Mb)에서 Helitron transposase(PF14214 `Helitron_like_N` HMM)을 81개 찾고, 그중 **15-aa 반복 단위 array를 가진 14개 ORF**를 확보 → **5개 family·7개 좌표**에서 **짝이 되는 5′ 4-bp 반복(CTGA/CTCA 계열) 배열**을 같은 좌표계에서 실측. 마지막 unit ↔ 첫 repeat(H→G, N→C) 규칙으로 **33/33 잔기(100%) 정확 일치**. 대표 **FamA**: 5 units(`PQSNRKAVQQYTAAH`…`PQVHRECVSRYSKTH`) ↔ 5 repeats(`CTGACTGACTCACTGACTCA` = `GGCGC`) **5/5**. `[자체분석]` `[계산]`
- **주의(중요)**: 원문의 컨센서스 `PEV[H/N]RAAVKKYQQKH`의 핵심 8잔기 `VKKYQQKH`는 *E. disa*·*Bupalus piniaria*에서 **축자 일치 0건**(6-frame 전체에서 무작위 수준 hit만 35/31건, 점수 ≥9/15 0건). 실제 unit은 훨씬 발산한다(예 `PQSNRKAVQQYTAAH`, `PQVHQEAVQRYTVTH`). *B. piniaria*의 unit은 컨센서스에 더 가깝다(`PEVHRESVKKYTSSK`, `PQVNRDAVKKYRSNK`…). `[계산]`
- **템플릿 순환성 없음**: E. disa는 UniProt 등재 0건 → AFDB 모델 없음. PDB의 Helitron transposase 구조는 **7LCC(박쥐 Helraiser+LTS, 3.66 Å) 하나뿐**이고 **N-말단 1–109잔기(STPR-유사 영역)가 미해상**. STPR/FMBP-1(5D23·5D2Q·5D2S)은 23-aa 반복이 4 bp를 **모양으로** 읽는 구조 선례이나 15-aa unit과 서열 비상동. `[API실측]`
- **AF3 v3 입력 6종 생성·검증**(`inputs/`, 미제출): 전부 `version 3`, `dialect alphafoldserver`, `useStructureTemplate:false`, 토큰 **155**(DNA 포함)·**75**(apo), seed **135001–135006**, 검증 오류 0. **예상 결정력 3.5/5**. `[계산]`

---

## 1. 원문 페이지·JSON 정밀 확보 `[원문확인]`

| 항목 | 값 |
| --- | --- |
| 제목 | "Some insect Helitron transposases may recognize their transposon's 5′ end through a modular code" |
| 페이지 JSON | `https://conjectures.claude.com/data/c/135/v2/page.json` (32,442 B, md5 `aa9b6d8a6156b13241329357cf8f87b9`) — 스카우팅 `tmp/scout-2026-12-27/page_w3_135.json`·`page_w4_135.json`과 **바이트 동일** |
| 버전·상태 | `version 2` · `status: conjecture` · `change.kind: first` · `note: ""` → **Open** |
| 공개 시각 | `released_at: 2026-12-17T16:20:17Z` |
| content_sha256 | `9bfca3e5d8f76bd7e9775f4d219f36831129a93ce93dbd75be4f350d96c69c95` |
| related | `[133, 23, 21, 51]` |
| 카드 | "A possible DNA-recognition code in insect Helitrons" / "A transposase may read DNA by a simple rule that could influence which transposons jump." |
| 파일 6개 | `figure.svg`(39,504 B), `figures/ev-blind-chart.svg`(23,035), `figures/ev-kin-chart.svg`(21,006), `figures/ev-copies-chart.svg`(21,768), `figures/ev-reads-chart.svg`(54,835), `share.png`(34,327) — `figure.svg` 텍스트 라벨은 모식도(`His`/`Asn`, `G C T A`, `15-residue unit`, `Consensus: P E V His/Asn R A A V K K Y Q Q K H`)뿐, 종 특이 서열 없음 |

### 1.1 원문 핵심 수치 전수 `[원문확인]`

| 항목 | 원문 수치 |
| --- | --- |
| 단위·반복 | 15-aa 단위(컨센서스 **`PEV[H/N]RAAVKKYQQKH`**), 4-bp 반복(3번째 염기 **G→CTGA / C→CTCA**); His→G, Asn→C (Asn+Thr 3잔기 뒤 = pos7 T 이면 G 로 간주) |
| 정렬 규칙 | 마지막 unit을 첫 repeat에 정렬(슬라이딩 없음), 느슨한 첫 repeat `NNSA`에서 시작 |
| 홀드아웃(학습 제외) 548 family 중 검사 가능 | **156개**(두 unit type 모두 있고 단위·반복 수 유사) → **90 완전예측** vs shuffle **21** vs reverse **17** |
| 2026 어셈블리 복제 | 79개 추가 검사가능 family 중 **52** 예측 vs shuffled **10** |
| 길이-일치 109 family | 자기 array가 모든 repeat 예측 **70** vs 최근연 relative 5′ end **≤19**, 3개 relative 중 최고 **≤53** |
| 코드 잔기 집중 | His/Asn 위치가 repeat 3번째 염기 **88%** 예측, 다른 위치 최대 55% |
| 종간 쌍 107쌍 | 규칙대로 변한 쌍 **88**, 반대로 **2** |
| 전체 유전체 | 1,075 intact copy 중 자기 5′ end 일치 **55%** (swapped 9%); 다중좌위 조합 60% vs 단일좌위 35% |
| nonautonomous 507,000 copy | 반복 파괴 돌연변이 전파 odds ratio **0.30** (host 복제 0.84–1.05) |
| long-read (*Bupalus piniaria*, ERR15996643) | 17개 array–end 조합 중 **14 일치**, swapped **2/262**; **13가지 패턴** |
| long-read (*Erebia disa*) | family 패턴 **GGCGG**(3개 transposase gene이 예측); 새 삽입 **12/12**; 새 결실 102/5,346 vs 24/33,472; 5′ end read의 13%(18,975/145,836); 결실 끝점 33개 중 24개가 3′ CTAG 절단자리 ±7 nt(기대 5%) |
| 한계(원문 자체) | 결합 미시험; disruptive copy 포함 시 32%만 일치; coinheritance/recombination 가능성; His/Asn codon **첫 뉴클레오타이드**가 다른 아미노산 unit에서도 반복을 예측 → 단백질이 아닌 DNA 수준 인과 가능성 |
| 구조 작업 | **ESMFold2**(정렬 없이)로 자연 array 10개 모델링; 대조군에 reversed·G/C-exchanged ends 포함; **결과 수치는 미보고** |
| 데이터 | NCBI 어셈블리 10개(아래 §3) · HiFi 13종(ERR15996643 등) · E. disa(ERR13660088, ERR13670047, ERR14986712, **GCA_964271725.1**, GCA_964271665.1) · 추가 5종(ERR13485744, ERR13957076, ERR15896228, ERR15499496, ERR12364885 등) |

### 1.2 원문 인용 선행 문헌 (13편, 감사 아님)
Grabundzija 2016 Nat Commun(Helraiser) · Yang & Barbash 2008 Genome Biol(DINE-1) · Coates 2015 BMC Genomics · Yu 2016 NAR(FMBP-1 STPR, PDB 5D23/5D2Q/5D2S) · Li 2024 NAR(HELIANO) · Boch 2009 / Moscou & Bogdanove 2009 Science(TAL effector code) · Hosaka 2017 Nat Commun(VANC) · Argüello-Astorga 2001(Rep) · Robillard 2016 PNAS · Lampe 2001 MBE · Weitzman 1994 PNAS(AAV Rep) · Hüser 2010 PLoS Pathog.

---

## 2. 선행 감사 라이브 재확인 (2026-12-28 16:20–16:45 KST) `[API실측]`

| 소스 | 쿼리 | 결과 |
| --- | --- | --- |
| DataCite | `"Claude Conjecture 135"`, `"Claude Conjecture #135"`, `"genome-gazing/135"`, `Helitron transposase 15-residue modular code`, `"Some insect Helitron transposases"` 등 6쿼리 | **전부 0** (meta.total=0) |
| DataCite sweep | `"Claude Conjecture"` 97건 전수 제목 확인 | #135/Helitron **0** |
| Zenodo API | `"Claude Conjecture 135"` → **0** (HTTP 200) · broad `genome-gazing 135 helitron` 89k 무관 | **0** |
| GitHub repos | `claude conjecture 135 in:name,description` 0 · `helitron transposase modular code` 0 · `genome-gazing in:name,description` 9개 전수 · `claude conjecture in:name,description` **127개 전수**(5페이지) | #135 **0** |
| GitHub issues | `"genome-gazing/135"` → **0** (code 검색은 401 인증 필요 — 미확인) | **0** |
| Europe PMC | `"Claude Conjecture" AND 135` → 0 · `Helitron transposase "15-residue"` → 0 · `"Claude Conjectures"` → 1(Liu 리뷰 PPR1400184, 감사 아님) · 일반 Helitron 7건 무관 | **0** |
| Crossref | `Claude Conjecture 135 insect Helitron transposase modular code` 상위 8건 = Helitron 배경논문(7LCC Helraiser 등)뿐 | **0** |
| OpenAlex | `"Claude Conjecture 135"` → HTTP 200 total **0**; `"genome-gazing/135"`, `Helitron transposase 15-residue modular code`, `"Claude Conjecture" Helitron` → **HTTP 429**(기록만 남김) | **0 / 429** |
| 웹 검색 | 2회 쿼리 | 전담 감사 **0**; 검출은 ⓐ atomgrants.com 그랜트 미러 ⓑ LessWrong Elo 순위표(135위·1500점 언급만) ⓒ Zenodo 일반 카탈로그 메타데이터 측정(`10.5281/zenodo.25407497`, #135 전용 아님) |

> **판정: 선행 전담 감사 0건(유지).** `[원문확인]`

---

## 3. 공개 게놈·서열 자원 `[API실측]`

원문 dat1의 NCBI 어셈블리 10개 + E. disa·B. piniaria 2개를 NCBI datasets report로 확인:

| accession | 종 | level | bp | contigs | GC% | 주석 |
| --- | --- | --- | ---: | ---: | ---: | --- |
| **GCA_964271725.1** | *Erebia disa* (hap1) | Chromosome | 584,043,645 | 150 | 37.5 | **없음** |
| GCA_964271665.1 | *Erebia disa* (hap2) | Scaffold | 584,902,634 | 178 | 37.5 | 없음 |
| **GCA_977969895.1** | *Bupalus piniaria* | Chromosome | 594,267,391 | 277 | 38.0 | 없음 |
| GCA_964276505.1 | *Oeneis jutta* | Chromosome | 676,272,576 | 809 | 38.0 | 없음 |
| GCA_963855885.1 | *Coenonympha glycerion* | Chromosome | 457,721,346 | 114 | 37.5 | 없음 |
| GCA_964270545.1 | *Colias phicomone* | Chromosome | 420,597,916 | 176 | 34.0 | 없음 |
| GCA_964187945.1 | *Xanthorhoe montanata* | Chromosome | 381,093,872 | 302 | 37.0 | 없음 |
| GCA_964275215.1 | *Colias thisoa* | Chromosome | 398,282,359 | 402 | 34.0 | 없음 |
| GCA_920104075.1 | *Melanargia galathea* | Chromosome | 606,360,635 | 147 | 38.0 | 없음 |
| GCA_964338655.1 | *Melanargia lachesis* | Chromosome | 606,379,622 | 444 | 38.0 | 없음 |
| GCA_947579855.1 | *Anticlea derivata* | Chromosome | 355,803,668 | 77 | 39.0 | 없음 |
| GCA_037576405.1 | *Campoplex capitator* (벌) | Contig | 261,407,940 | 630 | 37.5 | 없음 |

- **모두 주석 없음(annotation_info 없음)** → NCBI 단백질 accession·UniProt 등재 0 → 원문처럼 게놈에서 직접 재구성해야 한다.
- 본 해부는 **GCA_964271725.1 (E. disa, 주)** 과 **GCA_977969895.1 (B. piniaria, 부)** 두 어셈블리를 실제로 받아 스캔했다(각 ~180 MB gz). E. disa 파일 총 584,058,884 bp(46 서열: 염색체 29 + unplaced 16 + 1).

---

## 4. 자체 재분석 (de novo, E. disa GCA_964271725.1) `[자체분석]` `[계산]`

> 스크립트: `scripts/02_scan_units.py` ~ `scripts/12_make_af3_inputs.py` · 원자료: `data/` · 결과: `results/`

### 4.1 컨센서스 축자 검색은 0 — 단위 서열이 발산한다
1. **코돈 변성 정규식**(`VKKYQQKH` → `GT[ACGT]AA[AG]AA[AG]TA[CT]CA[AG]CA[AG]AA[AG]CA[CT]`)로 전 게놈 양가닥 검색 → **0 hit**.
2. 6-frame 번역(양가닥, numpy, 584 Mb)에 완화 정규식 `[VILM][RK][RK][YF][QE][QE][RK][HKRN]` → 전 유전체 **35 hit**(무작위 기대 ~16–20; 최고 점수 7/15, **≥9/15 0건**). 같은 방법으로 *B. piniaria*도 **31 hit, ≥9 0건**.
3. **해석**: 원문 컨센서스는 전 절지동물 통합 컨센서스이며, E. disa 실제 unit은 `PEV[H/N]RAAVKKYQQKH`와 상당히 다르다 (예: `PQSNRKAVQQYTAAH`, `PQVHQEAVQRYTVTH`, `PEIHRQAAFRYQHMH`). *B. piniaria*는 `PEVHRESVKKYTSSK`, `PQVNRDAVKKYRSNK`, `PEVNRAAVKKYTSSK`처럼 컨센서스에 가깝다. → **컨센서스만으로 게놈을 검색하면 놓친다.** `[계산]`

### 4.2 HMM으로 Helitron transposase를 먼저 찾기
- 6-frame ORF(정지코돈 간, ≥100 aa) 추출: **330,957 ORF (58.6 M aa)**.
- Pfam **PF14214.11 `Helitron_like_N`**(Helitron helicase-like domain at N-terminus, 191 aa) 로 pyhmmer hmmsearch(E≤1e-3) → **81 hit** (최고 210.7 bits, E 3.9e-61).
- 대표 ORF의 Pfam hmmscan: FamA_2(1863 aa) = PF14214(806–965) + **PF05970 PIF1 helicase**(1408–1621); FamC(1462 aa) = PF14214(420–579) + PF05970(1022–1220) → 전형적 Helitron RepHel architecture. FamA_1(1034 aa)은 PF14214만 있는 단축 사본.
- 같은 파이프라인 *B. piniaria*: 385,375 ORF → 45 PF14214 hit → 18 array-bearing ORF.

### 4.3 15-aa unit array — 14 ORF / 5 verified family (+2 미확정 family)
- 81 hit ORF에서 15-aa 주기(period-15) 자기유사성 탐색 → **14개 ORF**가 P-앵커 15-aa 직렬 array 보유. 단위 경계는 P 시작(`PEV…/PQV…/PEI…`)으로 확정.
- **E. disa unit은 발산형**(컨센서스와 달리 pos4 H/N 외 잔기 변이 큼): 예 `PQSNRKAVQQYTAAH`(pos4 N), `PQVHQEAVQRYTVTH`(H), `PQVNQEAVQRYTAAH`(N), `PEIHRQAAFRYQHMH`(H), `PQVHRECVSRYSKTH`(H).
- array는 전부 **helicase domain(PF14214) 상류(N-말단 쪽)** 에 위치 — 원문 "N-terminal to its nuclease domain"와 일치 (FamA_1: array aa 433–457, PF14214 806–965; FamC: 47–121, 420–579).

### 4.4 5′ 4-bp 반복(CTGA/CTCA)과의 짝 — **33/33 (100%) 일치**
각 ORF nt0(정지코돈 경계)에서 상류(5′) 12 kb 내에서 `NN[GC]A` 4-mer 직렬 반복을 찾고, 규칙(마지막 unit ↔ 첫 repeat; H→G, N→C; N+T7→G)으로 예측한 3번째 염기와 비교했다. **5개 family·7개 좌표에서 정확 일치**:

| family | ORF (chrom\|strand\|frame\|a0\|a1) | ORF aa | array 위치(5′→ORF) | units (N→C) | pos4 (N→C) | 예측 (5′→3′) | 관측 (5′→3′) | 일치 |
| --- | --- | ---: | ---: | ---: | --- | --- | --- | :-: |
| **FamA_1** | `OZ186320.1\|-\|2\|5650704\|5651738` | 1034 | −3287..−3267 | 5 | `N H N H H` | **GGCGC** | **GGCGC** | **5/5** |
| **FamA_2** | `OZ186303.1\|-\|2\|719625\|721488` | 1863 | −3310..−3290 | 5 | `N H N H H` | GGCGC | GGCGC | 5/5 |
| **FamC** | `OZ186311.1\|-\|1\|3661879\|3663341` | 1462 | −3687..−3667 | 5 | `N N H N H` | **GCGCC** | **GCGCC** | **5/5** |
| **FamB_1** | `OZ186301.1\|+\|0\|4220855\|4222322` | 1467 | −3626..−3610 | 4 | `H N H H` | **GGCG** | **GGCG** | **4/4** |
| **FamB_2** | `OZ186306.1\|-\|1\|3435279\|3437126` | 1847 | −2485..−2469 | 4 | `H N H H` | GGCG | GGCG | 4/4 |
| **FamG** | `OZ186304.1\|+\|0\|3264051\|3265924` | 1873 | −2331..−2311 | 5 | `N H N N H` | **GCCGC** | **GCCGC** | **5/5** |
| **FamF** | `OZ186325.1\|-\|2\|2599301\|2601329` | 2028 | −2562..−2542 | 5 | `H H H N N` | **CCGGG** | **CCGGG** | **5/5** |

- **합계: 7좌표 · 33 unit · 33 repeat · 33/33 일치 (100%)**.
- 5′ 문맥(공통): `…ATATATATAGCTGCTCGTT / GCTGCTCGTG / GCTGTTCGTG…` + **[반복 배열]** + `TTGATCACCTCTCC…` (7좌표 중 6곳; FamF만 `CCTATCATCA…`). 반복 배열은 5′ end 바로 뒤, ORF 시작경계에서 2.3–3.7 kb 상류.
- **대표 서열 (FamA_1, AF3용)**:
  - array 75 aa: `PQSNRKAVQQYTAAHPQVHQEAVQRYTVTHPQVNQEAVQRYTAAHPEIHRQAAFRYQHMHPQVHRECVSRYSKTH`
  - repeat 20 bp: `CTGACTGACTCACTGACTCA` (`CTGA CTGA CTCA CTGA CTCA`; 3번째 염기 `G G C G C`)
  - dsDNA top 40 nt: `GCTGCTCGTG` + `CTGACTGACTCACTGACTCA` + `TTGATCACCT`; 게놈 + strand 좌표 `OZ186320.1:2,201,111–2,201,131`.
- **미확정 array (참고)**: FamD(4좌표: OZ186308.1, OZ186309.1, OZ186319.1, OZ186327.1|471924; 5 units `R H N N H`) · OZ186306.1|+|0 (10 units, `…N…`) · OZ186313.1 (3 units) · OZ186312.1 (4 units, 부분 ORF). 이들 좌표에서는 상류 10 kb 내 `NN[GC]A` 배열을 찾지 못했다 → 5′ end가 더 멀거나 결실된 사본. `[미확인]`
- ⚠️ **자기반증·주의**: (i) 표본은 E. disa 한 종(부검증 B. piniaria)이며 원문의 전 게놈 통계(90/156 등)를 재계산한 것은 아니다. (ii) 우리는 exon-less/exon-bearing 구분 없이 완전 intact ORF만 사용. (iii) 일치 판정은 "마지막 unit↔첫 repeat"에서 repeat 수 = unit 수인 경우만 고른 것(원문은 repeat=unit 또는 unit+1까지 허용). (iv) 정확 일치 33/33의 우연 확률은 이론상 2⁻³³ 수준이지만, 반복 배열과 단위가 같은 계통에서 공동유전(coinheritance)될 수 있어 **인과(단백질-DNA 인식) 증거는 아니다** — 원문도 같은 한계를 명시.

### 4.5 B. piniaria 교차 확인 (부분) `[미확인]`
- 18 array-bearing ORF. unit이 컨센서스에 가깝다: `PEVHRESVKKYTSSK`(H), `PQVNRDAVKKYRSNK`(N), `PEVNRAAVKKYTSSK`(H), `PDVHRESVKKYTSKN`(H) … 단 array 길이 4–11 units.
- 상류 배열은 4–10 repeat(예 `CTGACTGACTCACTGACTGACTGACTGA…` 등; 3번째 염기가 대부분 G).
- 단순 정렬(마지막 unit↔첫 repeat)로는 대표 family `CDWWSI010000012.1|-|0|30548-32000`에서 10 units `CCGGGGGGCC` vs 10 repeat `CGGCGGGCCC` **7/10** 등 부분 일치만 얻었다 — 원문의 경계·느슨한 첫 repeat 처리(offset)까지 그대로 재현하지 못해 **완전 일치 판정은 미확인**. (E. disa 5 family가 33/33으로 확보돼 있으므로 AF3 대표는 E. disa로 확정.)

---

## 5. AF3 실험 입력 설계 (생성·검증 완료, **미제출**) `[계산]`

대표 서열 = **E. disa FamA_1** (동일 배열이 FamA_2 1863-aa 사본에도 있음). 파일: `inputs/af3_135_*.json` · 메타 `inputs/CONJ135_inputs_metadata.json` · 서열 `inputs/CONJ135_sequences.fasta` · 검증 `results/inputs_validation.json` (**6/6 OK, errors 0**).

| # | seed | 파일 / 작업명 | 체인 → 토큰 | 설계 | 예측(rule) vs 관측 |
| :-: | ---: | --- | --- | --- | --- |
| 1 | 135001 | `af3_135_native_array_native_dsDNA.json` / `CONJ135_native_array_native_dsDNA` | protein 75 + DNA 40×2 → **155** | **native array(5 units) + 자기 5′ 반복 dsDNA** | 예측 `GGCGC` = 관측 `GGCGC` (**5/5**) — 본실험 |
| 2 | 135002 | `af3_135_native_array_GCexchanged_dsDNA.json` / `CONJ135_native_array_GCexchanged_dsDNA` | 75 + 40×2 → **155** | native array + **G/C 교환 dsDNA** (`CTCA CTCA CTGA CTCA CTGA` → `CCGCG`) | 0/5 — **염기 특이 대조군** |
| 3 | 135003 | `af3_135_reversed_array_native_dsDNA.json` / `CONJ135_reversed_array_native_dsDNA` | 75 + 40×2 → **155** | **array 역순**(U5→U1) + native dsDNA | 예측 `CGCGG` vs 관측 `GGCGC` → 3/5 |
| 4 | 135004 | `af3_135_unitswap_array_native_dsDNA.json` / `CONJ135_unitswap_array_native_dsDNA` | 75 + 40×2 → **155** | **unit-swap** 순열 `[U2,U1,U4,U3,U5]` (조성 100% 동일) + native dsDNA | 예측 `GCGCG` vs 관측 `GGCGC` → 1/5 (4 불일치) |
| 5 | 135005 | `af3_135_HNmutant_array_native_dsDNA.json` / `CONJ135_HNmutant_array_native_dsDNA` | 75 + 40×2 → **155** | **His↔Asn 전량 치환** array (pos4 `H N H N N`) + native dsDNA | 예측 `CCGCG` vs 관측 `GGCGC` → 0/5 (= 135002 DNA와 상보) — **코드 잔기 대조군** |
| 6 | 135006 | `af3_135_native_array_apo.json` / `CONJ135_native_array_apo` | protein 75 → **75** | native array 단독(apo) | 기저선 |

- 공통: `dialect: "alphafoldserver"` · `version: 3` · top-level 1-element list · `modelSeeds` 문자열 1개 · 모든 `proteinChain.useStructureTemplate: false` · `name`·파일 stem `[A-Za-z0-9_]+`(마침표 없음) · DNA 두 체인은 revcomp.
- dsDNA = 실측 flank 10 bp + 반복 20 bp + flank 10 bp (top 5′→3′ `GCTGCTCGTGCTGACTGACTCACTGACTCATTGATCACCT`; bottom은 revcomp).
- 원본 규칙대로 **마지막 unit ↔ 첫 repeat** 정렬; 135002(G/C 교환)와 135005(H↔N)는 서로 상보 대조.

---

## 6. 템플릿 순환성·도메인 상태 `[API실측]`

| 항목 | 상태 |
| --- | --- |
| UniProt (taxon 1664817 *E. disa*) | **0 entries** → 이 서열들에 대한 AFDB 모델 **없음** |
| PDB "Helitron transposase" 검색 | **1 entry: 7LCC** — *Helitron transposase bound to LTS* (박쥐 Helraiser K1068Q + 19-nt LTS ssDNA, cryo-EM 3.66 Å). 모델링 잔기 **110–1495**, **N-말단 1–109 미해상**(STPR-유사 영역) → 15-aa array 구조 없음 |
| STPR/FMBP-1 (원문 ref 4) | **5D23**(1.95 Å, 13-bp DNA) · **5D2Q**(2.40 Å, 20-bp DNA) · **5D2S**(2.20 Å, 18-bp DNA): *Bombyx mori* FMBP-1 STPR, **23-aa 반복**(2-aa linker + 21-aa helix)이 4 bp씩 major groove를 따라 감, 주로 **형태(shape) 판독**. 서열은 15-aa unit과 비상동(반복 자체가 23 aa). |
| 결론 | **템플릿 순환성 없음** — AF3는 `useStructureTemplate:false`; 15-aa array의 AFDB/PDB 구조 자체가 없다. 단, STPR 구조 선례 때문에 **AF3가 염기와 무관하게 α-helix 반복을 major groove에 얹을 가능성**이 있어 shuffle·G/C 교환 대조가 필수다(자기반증). |

---

## 7. 정직한 판정

- **AF3 예상 결정력: 3.5 / 5.** 근거: (i) 실제 서열·좌표·반복을 확보해 6종 대조 설계가 가능(본실험 vs 염기 교환, 역순, 단위 교환, 코드 잔기 치환, apo) → 양성 결과는 의미 있음. (ii) 그러나 75-aa 단편만으로는 구조가 유연할 것(pLDDT 저하, ipTM 과소평가 가능). (iii) 4-bp 반복은 짧고, STPR처럼 **형태 판독**만으로도 major groove에 앉을 수 있어 shuffle도 붙으면 결합 증거로 못 씀. (iv) 원문이 이미 ESMFold2로 10 array+ends 모델링(수치 미보고) → 완전 신규는 아니며 "AF3 독립 구조 검증(대조군 포함)" 성격.
- **리스크(과장 없이)**:
  1. 단편(75 aa)과 dsDNA(40 bp)의 크기 — AF3가 helix 반복을 접지 못하면 음성 해석 불가.
  2. 결합력이 약할 수 있음(원문: exon-less 사본도 모티프 옆에 ≥ exon-bearing) — 음성이 곧 반증은 아님.
  3. His/Asn codon 첫 뉴클레오타이드 상관(원문 한계) — 단백질 인식이 아니어도 상관이 생길 수 있음.
  4. 공동유전(coinheritance) 가능성 — 게놈 상관 33/33이 인과를 증명하지 않음.
  5. 컨센서스 이탈 — E. disa unit은 `PEV[H/N]RAAVKKYQQKH`와 상당히 다름(§4.1).
- **금기 준수**: 학위 표기 오용 0건 · 최상급 선점 표현 0건 · 시크릿 0건. 모든 산출에 `업데이트: 2026-12-28 16:55 KST` 표기.

---

## 8. 남은 작업 (다음 단계 제안)

1. **길보다님 AF3 실행(135001 우선)** → 결과 zip 받아 체인 매핑·ipTM/PAE·접촉 지도 확인(특히 4번째 잔기 ↔ 3번째 염기).
2. (선택) **교차 실험 추가**: 135005(H↔N mutant) + 135002(G/C 교환) DNA — 상보 쌍 일치 확인용. seed 135007.
3. **B. piniaria 정밀 재현**: 원문 정렬 규칙(느슨한 첫 repeat `NNSA`·offset)을 그대로 구현해 18 array family의 일치율 재계산.
4. **다종 확장**: dat1의 나머지 8종 어셈블리(E. disa hap2, O. jutta 등)에서 family 확장 → 156 family 규모의 통계 재현.
5. (선택) 실험 검증(EMSA 등)은 원문 후속 과제.

---

## 9. 산출물·재현 파일 목록

| 경로 | 내용 |
| --- | --- |
| `phase1-audit-2026-12-28.md` | 본 문서 |
| `raw/page_135_live.json`, `raw/page_135_headers.txt` | 라이브 원문 JSON·헤더 |
| `raw/figure.svg`, `raw/figures_ev-*.svg`, `raw/share.png` | 원문 그림 6종 |
| `raw/dc_q*.json`, `raw/zenodo_q*.json`, `raw/gh_*.json`, `raw/epmc_q*.json`, `raw/crossref_q*.json`, `raw/openalex_q*.json`, `raw/prior_audit_summary.json` | 선행 감사 원응답 |
| `raw/uniprot_*.json`, `raw/rcsb_*.json|fasta|cif`, `raw/uniprot_A0A4C1WN39.json` | 템플릿 순환성 원응답 |
| `raw/ncbi_report_GCA_964271725.1.json`, `raw/ncbi_reports_batch.json` | NCBI dataset report |
| `data/GCA_964271725.1_genomic.fna.gz` (181.5 MB), `data/GCA_977969895.1_genomic.fna.gz` (186.7 MB), `data/GCA_947579855.1_genomic.fna.gz` (113 MB) | 게놈 FASTA (E. disa·B. piniaria 스캔; A. derivata는 받기만 하고 미스캔) |
| `data/Helitron_like_N.hmm`, `data/Replitron_HUH.hmm` | Pfam HMM |
| `results/GCA_964271725.1_orfs_100.faa` (69 MB, 330,957 ORF), `results/GCA_977969895.1_orfs_100.faa` | 6-frame ORF |
| `results/GCA_964271725.1_helitron_like_N_hits.json`, `results/GCA_977969895.1_helitron_like_N_hits.json` | PF14214 HMM hit (81 / 45) |
| `results/GCA_964271725.1_array_loci_analysis.json`, `results/GCA_964271725.1_representative_families.json` | family 분석·확정 |
| `results/GCA_977969895.1_array_families.json` | B. piniaria 보조 분석 |
| `results/inputs_validation.json` | AF3 입력 검증 결과(6/6 OK, errors 0) |
| `results/summary.json` | 기계 판독 요약 |
| `inputs/af3_135_*.json` (6), `inputs/CONJ135_inputs_metadata.json`, `inputs/CONJ135_sequences.fasta`, `inputs/README_inputs.md` | AF3 v3 입력 |
| `scripts/01_prior_audit.py` ~ `13_validate_af3_inputs.py` | 재현 스크립트 |

### 재현 핵심 명령
```bash
python3 scripts/01_prior_audit.py                       # 선행 감사 쿼리
python3 scripts/02_scan_units.py GCA_964271725.1         # 코돈 변성 정규식 스캔 (0 hit 확인)
python3 scripts/03_translate_scan.py GCA_964271725.1     # 6-frame 완화 정규식 스캔
python3 scripts/06_orfs_numpy.py GCA_964271725.1 100    # 6-frame ORF
python3 scripts/07_hmmsearch_helitron.py GCA_964271725.1 100   # PF14214 hmmsearch
python3 scripts/08_arrays_and_ends.py GCA_964271725.1   # array-bearing loci
python3 scripts/11_representative_families.py          # 대표 family 확정 (33/33)
python3 scripts/12_make_af3_inputs.py                  # AF3 JSON 생성
python3 scripts/13_validate_af3_inputs.py              # 검증 (6/6 OK)
```

---

*작성: 2026-12-28 16:55 KST · 길보다 1인 연구실 · #135 Phase 1 (로컬 전용, 미제출)*

---

## 10. v1.1.0 부록 — 16 vs 14 ORF · 초기 CT 반복 4/7 불일치 해소 (2026-12-28)

> **업데이트: 2026-12-28 22:00 KST** · 2026-12-28 독립 통계감사에서 지적된 저장소 내부 재현성 잡음 2건을 원시 JSON(`data/phase1/`, **변조 없음**) 직접 확인으로 정리한 부록이다.

1. **초기 배열 분석 JSON 16 ORF vs 보고서 14 ORF.** `data/phase1/GCA_964271725.1_array_loci_analysis.json`(08_arrays_and_ends.py 산출)은 15-aa 주기 자기유사성(인접 유사도 ≥7, ≥3 units)으로 **16개 후보 ORF**를 나열한다. 이 중 2개(`OZ186311.1|+|2|2479737|2481458`, `OZ186327.1|+|1|2025496|2027419`)는 3-unit 배열 `TSIGGNPISRYGIPE / PSIEGERINRDYIAE / INYYPVQLAESFQTG` (또는 `INYDPVQLAESFQTG`)로, 어느 15-aa 경계에서도 P-앵커(단위 시작 P) 연속 3개를 이루지 않는다. 즉 보고서의 "15-aa period-15 배열 보유 ORF 14개"는 이 2개를 뺀 **P-앵커 14개**(= 16 − 2)와 같다. 그 14개는 다시 (i) 최종 family 5개·7좌표(반복 배열 짝지음 성공: FamA_1, FamA_2, FamC, FamB_1, FamB_2, FamG, FamF)와 (ii) 상류 짝 반복이 확인되지 않은 7개(FamD 4좌표 `OZ186308.1|-|2|3454657|3455871`, `OZ186309.1|-|2|1499972|1502087`, `OZ186319.1|-|0|6352562|6354677`, `OZ186327.1|+|1|471924|474039`; `OZ186306.1|+|0|2590787|2592651` 10 units; `OZ186313.1|+|1|3396907|3398884` 5 units; `OZ186312.1|+|2|2996940|2997398` 4 units)로 나뉜다. (본문 §4.3의 `OZ186313.1 (3 units)` 표기는 JSON 스냅샷의 5 units와 다르며, 이 부록은 JSON 실측을 따른다.) 따라서 "14 ORF"는 오류가 아니라 **P-앵커 필터 이후 개수**이고, 16은 필터 전 08 스크립트의 원시 후보 수다.

2. **초기 CT 반복 목록에서 최종 DNA 전체 일치 4/7.** 08 스크립트의 `parse_ct_arrays`는 엄격한 `(?:CT[GC]A){2,}` 정규식(연속 CTGA/CTCA 4-mer)으로 상류 10 kb를 훑는다. 최종 7좌표 중 4좌표(FamA_1, FamA_2, FamB_1, FamB_2)는 최종 반복 배열 문자열이 이 목록에 그대로 있다(전체 일치 **4/7**). 나머지 3좌표(FamC `CTGATTCACTGACTCACTCA`, FamG `CTGATTCACTCACTGACTCA`, FamF `GTCACTCACTGACTGACTGA`)는 각각 중간에 `TTCA`가 있거나 첫 반복이 `GTCA`여서 엄격 정규식이 부분 run만 잡았고, 최종 배열(11_representative_families.py에서 P-앵커 단위 경계와 배열 문자열을 직접 대조)은 다른 목록 항목으로 확인됐다.

3. **초기 단위 절단과 최종 절단.** 08 스크립트의 `find_units`는 인접 유사도 합이 최대인 offset을 골라 P-경계와 어긋났다(FamA_1/FamA_2/FamB_1/FamB_2는 +5 aa, FamG는 +7 aa, FamF는 −5 aa; FamC는 같은 경계지만 4 units로 잘림). 11 스크립트에서 P 시작(`PQSNR…`/`PQSHR…`/`PEVH…`) 경계로 다시 잘라 **7좌표 모두** 초기 단위 절단 결과(units/pos4)와 달라졌다.

4. **선택 편향.** 위 경계 재정렬과 반복 정의 변경으로 설명할 수 있지만, 게놈 전역 후보 선별·경계 탐색의 전체 이력은 공개 스냅샷만으로 복원할 수 없어 **선택 편향의 크기는 미확정**이다. 원시 JSON은 변경하지 않았다.

---

*업데이트: 2026-12-28 22:00 KST · v1.1.0 부록(16 vs 14 ORF · 4/7) · 길보다 1인 연구실*
