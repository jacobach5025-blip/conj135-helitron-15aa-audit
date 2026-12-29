# scripts/ — #135 로컬 프리프린트 패키지 재현 스크립트

**업데이트: 2026-12-29 10:00 KST** · Version 1.2.0 (로컬 개정판 — v1.1.0 독립 통계감사·용어 교정 + v1.2.0 Cross-engine sensitivity analysis(Boltz-2 Scientific 5 vs 5); v1.0.0 공개 DOI 10.5281/zenodo.25711857 기준, 새 DOI 없음)

실행 순서:

| # | 스크립트 | 입력 → 출력 |
| :-: | --- | --- |
| 01 | `01_analyze_af3_15models.py` | `../../research/conjecture-135/af3_{native_native,native_GCexchanged,native_apo}/` 원시 AF3 출력 + `data/phase1/` 스냅샷 → `results/verified_numbers.json`, `results/af3_15model_table.csv`, `results/pos4_contact_slip_map.csv`, `results/per_residue_plddt_min_dist.csv` |
| 02 | `02_make_fig1_code_matrix.py` | `results/verified_numbers.json` → `figures/fig1_code_matrix_33of33.{png,pdf}` (33/33 코드 매트릭스·반복 배열·게놈 퍼널·검증 요약) |
| 03 | `03_make_fig2_apo_vs_dna.py` | → `figures/fig2_apo_vs_dna_15models.{png,pdf}` (Cα pLDDT·AA_PAE·pTM·chain-pair ipTM·PAE A→가닥·DNA pLDDT) |
| 04 | `04_make_fig3_clash_ranking_pos4_slip.py` | → `figures/fig3_clash_ranking_pos4_slip.{png,pdf}` (전역 has_clash 플래그 vs 임계치 이하 국소 중첩·ranking_score 역전·pos4 접촉 미끄러짐 지도; v1.0.0 동결 그림) |
| — | `analyze_boltz2_sensitivity.py` (**v1.2.0**) | `data/boltz2/sci5/`（5 vs 5 `run_context.json`·`confidence_*.json`·`pae_*.npz`·`plddt_*.npz`·`*.pdb.gz`·query-only MSA CSV）+ `data/boltz2/exploratory_1samp/` + AF3 원시 `full_data` PAE → `results/boltz2_sensitivity_v1_2_0.json`, `results/boltz2_sensitivity_v1_2_0.csv` (모델별 값·요약·정의·방향 인덱싱 검증·임계값 분포·AF3 교차 비교) |
| — | `08_make_fig4_boltz2_sensitivity.py` (**v1.2.0**) | `results/boltz2_sensitivity_v1_2_0.json` → `figures/fig_boltz2_sensitivity.{png,pdf}` (가닥평균 pair-ipTM·평균 PAE·PAE 최소 두 정의·`<2.0 Å` 접촉 비교) |
| 05 | `05_write_manuscript_md.py` | → `MANUSCRIPT.md` v1.2.0 (영문 원고; AF3 수치는 `verified_numbers.json`, 독립 감사 수치는 `independent_audit_v1_1_0.json`, Boltz-2 수치는 `boltz2_sensitivity_v1_2_0.json`에서 포맷; 보충자료 §S1 `Cross-engine sensitivity analysis`) |
| 06 | `06_build_ko_pdf.py` | → `MANUSCRIPT_KO.pdf` v1.2.0 (국문 ReportLab 조판; 모든 페이지에 `업데이트: 2026-12-29 10:00 KST`; 보충자료 S1·그림 4·표 S1-1–3) |
| 07 | `07_verify_package.py` | 패키지 무결성·PDF·금지 문자열(금지어·금지 용어·시크릿)·manifest·git 검사 (`--write-manifest`로 `results/sha256_manifest.txt` 재생성) |

- 01은 원시 AF3 출력에서 템플릿 `_ma_template` 0, 체인 서열·토큰·원자 수를 모델별로 assert하고, 요약 confidences의 chain-pair PAE 최소값과 full-data PAE 재계산을 교차 확인한다. Phase 1 33/33 매트릭스도 `data/phase1/GCA_964271725.1_representative_families.json`에서 본 스크립트가 규칙(마지막 unit ↔ 첫 repeat)으로 재유도한다. 01~04 및 `results/verified_numbers.json`·CSV·그림 1–3은 v1.0.0 빌드 산출물 그대로 동결했고, v1.1.0은 05·06·07과 문서, v1.2.0은 `analyze_boltz2_sensitivity.py`·`08_make_fig4_boltz2_sensitivity.py`·`data/boltz2/`·문서를 추가·갱신한다.
- `analyze_boltz2_sensitivity.py`는 패키지 안의 `data/boltz2/`만으로 Boltz-2 5v5를 재계산한다(체인 서열·원자 수·`confidence_score` 단조성 assert; `pair_chains_iptm`/`pair_chains_pae` 방향 인덱싱을 원시 `pae_*.npz`로 10/10 모델 검증; 같은 정의의 AF3 비교값은 `research/conjecture-135` 원시 `full_data` PAE에서 재계산).
- 스크립트·수치·문서의 `업데이트` 시각은 `CONJ135_UPDATE_TS` 환경변수(기본 `2026-12-29 10:00 KST`)로 일괄 지정한다.
- 실행 예:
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
