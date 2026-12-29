#!/usr/bin/env python3
# 업데이트: 2026-12-29 10:00 KST
"""07_verify_package.py — verify the #135 local preprint package.

Checks (no network, read-only except optional --out report / --write-manifest):
  * required files exist; 4 figures (PNG 300 dpi + PDF); 3 executed + 3 NOT EXECUTED input JSONs
  * results/verified_numbers.json internal consistency (3 conditions x 5 = 15 models, template-free,
    chain verified 15/15, no chain rearrangement, has_clash 0 in 15/15 vs <2.0 A in 10/10 DNA models,
    143 pairs <2.0 A, 53 pairs <1.5 A, ranking_score inversion apo m0 0.45 > native 0.40 > G/C 0.37,
    Phase-1 33/33 matrix, 31 compared metrics with 0 complete separation, pos4 canonical 2/50 etc.)
  * results/boltz2_sensitivity_v1_2_0.json (v1.2.0) internal consistency (10 models, medians, two PAE-min
    definitions, nested thresholds, direction verification 10/10, AF3 comparison, parameter conditions,
    raw-file provenance hashes under data/boltz2/)
  * MANUSCRIPT_KO.pdf: pages, bytes, SHA-256, per-page update stamp, margin check,
    glyph coverage per embedded font (0 missing), forbidden string / secret scan
  * text files: update stamp, forbidden degree/exaggeration/claim strings (0 hits), secret patterns (0 hits)
  * results/sha256_manifest.txt: covers every package file except .git/ and the manifest itself;
    every hash matches
  * git (if repo present): one commit, clean working tree, tracked file count

Usage:
  python3 scripts/07_verify_package.py [--out /path/outside/repo.json] [--write-manifest]
Exit code 0 if all checks pass, 1 otherwise.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
UPDATE_TS = os.environ.get("CONJ135_UPDATE_TS") or "2026-12-29 10:00 KST"
STAMP = f"업데이트: {UPDATE_TS}"

# built from code points so that the literal strings never occur in this package
FORBIDDEN = ["Pharm\u002eD\u002e", "\uc138\uacc4 \ucd5c\ucd08", "\ucd5c\ucd08", "world\u0027s first", "world\u2019s first"]
_CONTRA = "".join(chr(c) for c in [99,111,110,116,114,97,100,105,99,116,105,111,110])
_MOSUN = "".join(chr(c) for c in [0xBAA8, 0xC21C])
PDF_FORBIDDEN = FORBIDDEN + [_CONTRA, _MOSUN]  # v1.1.0: banned term pair removed from PDF
V11_DOCS = ["MANUSCRIPT.md", "README.md", "NOTICE.md", "CITATION.cff", "docs/phase1-audit-2026-12-28.md", "scripts/05_write_manuscript_md.py", "scripts/06_build_ko_pdf.py", "scripts/README.md"]
V11_PDF_PHRASES = ["\ud0d0\uc0c9\uc801 \uae30\uc220\ud1b5\uacc4", "\uc804\uc5ed \ucda9\ub3cc \ud50c\ub798\uadf8", "DNA \uc5f0\uad00 \uc608\uce21 \uad6c\uc870 \ubcc0\ud654", "24/24", "p=0.25", "\ud68c\ubb38"]
# v1.2.0 banned claims and required phrases (escaped so that the literals never occur in this file)
V12_FORBIDDEN = [
    "Independent structural validation", "independent structural validation",
    "\ub3c5\ub9bd \uad6c\uc870 \uac80\uc99d", "\uc120\ud638 \uc785\uc99d", "\uacb0\ud569\ub825\uc774 \ub354 \uac15",
    "\uacb0\ud569 \ud655\ub960 40", "\uc5f4\uc5ed\ud559\uc801 \uc548\uc815\uc131", "\uc5f4\uc5ed\ud559\uc801\uc73c\ub85c \uc548\uc815",
    "thermodynamic stability", "thermodynamically stable", "stronger binding",
    "\uac19\uc740 \uad6c\uc870\uc801 \uacb0\uacfc", "same structural result",
    "\uac00\uc124 \ubc18\uc99d", "\uac00\uc124\uc744 \ubc18\uc99d", "conjecture is refuted", "hypothesis is refuted",
    "\uc591\uadf9\ud654", "bimodal", "Bimodal",
]
V12_DOCS = ["MANUSCRIPT.md", "README.md", "NOTICE.md", "scripts/README.md", "data/boltz2/README.md",
            "scripts/05_write_manuscript_md.py", "scripts/06_build_ko_pdf.py", "scripts/analyze_boltz2_sensitivity.py",
            "scripts/08_make_fig4_boltz2_sensitivity.py"]
V12_PDF_PHRASES = ["Cross-engine sensitivity analysis", "Boltz-2", "0.594", "0.803", "14.29", "7.38",
                  "7.205", "3.155", "7.09", "3.06", "2.40\u20132.44", "use_potentials=True", "step_scale=1.638",
                  "query-only", "pair_chains_iptm[0][1]"]

REQUIRED = [
    "MANUSCRIPT.md", "MANUSCRIPT_KO.pdf", "README.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "NOTICE.md", "terms_of_use.md", ".gitignore", "requirements.txt",
    "results/verified_numbers.json", "results/independent_audit_v1_1_0.json", "results/af3_15model_table.csv",
    "results/pos4_contact_slip_map.csv", "results/per_residue_plddt_min_dist.csv",
    "results/sha256_manifest.txt",
    "data/phase1/summary.json", "data/phase1/GCA_964271725.1_representative_families.json",
    "data/phase1/GCA_964271725.1_array_loci_analysis.json",
    "data/phase1/GCA_964271725.1_helitron_like_N_hits.json",
    "data/phase1/GCA_977969895.1_array_families.json",
    "data/phase1/GCA_977969895.1_helitron_like_N_hits.json",
    "data/phase1/inputs_validation.json", "data/phase1/prior_audit_summary.json",
    "docs/phase1-audit-2026-12-28.md",
    "inputs/README_inputs.md", "inputs/CONJ135_sequences.fasta", "inputs/CONJ135_inputs_metadata.json",
    "inputs/EXECUTION_STATUS.json",
    "inputs/af3_135_native_array_native_dsDNA.json",
    "inputs/af3_135_native_array_GCexchanged_dsDNA.json",
    "inputs/af3_135_native_array_apo.json",
    "inputs/not_executed/af3_135_reversed_array_native_dsDNA.json",
    "inputs/not_executed/af3_135_unitswap_array_native_dsDNA.json",
    "inputs/not_executed/af3_135_HNmutant_array_native_dsDNA.json",
    "scripts/01_analyze_af3_15models.py", "scripts/02_make_fig1_code_matrix.py",
    "scripts/03_make_fig2_apo_vs_dna.py", "scripts/04_make_fig3_clash_ranking_pos4_slip.py",
    "scripts/05_write_manuscript_md.py", "scripts/06_build_ko_pdf.py",
    "scripts/07_verify_package.py", "scripts/README.md",
    "figures/fig1_code_matrix_33of33.png", "figures/fig1_code_matrix_33of33.pdf",
    "figures/fig2_apo_vs_dna_15models.png", "figures/fig2_apo_vs_dna_15models.pdf",
    "figures/fig3_clash_ranking_pos4_slip.png", "figures/fig3_clash_ranking_pos4_slip.pdf",
    "results/boltz2_sensitivity_v1_2_0.json", "results/boltz2_sensitivity_v1_2_0.csv",
    "figures/fig_boltz2_sensitivity.png", "figures/fig_boltz2_sensitivity.pdf",
    "scripts/analyze_boltz2_sensitivity.py", "scripts/08_make_fig4_boltz2_sensitivity.py",
    "data/boltz2/README.md",
    "data/boltz2/sci5/CONJ135_native_sci5/run_context.json",
    "data/boltz2/sci5/CONJ135_native_sci5/confidence_CONJ135_native_sci5_model_0.json",
    "data/boltz2/sci5/CONJ135_native_sci5/pae_CONJ135_native_sci5_model_4.npz",
    "data/boltz2/sci5/CONJ135_native_sci5/CONJ135_native_sci5_model_0.pdb.gz",
    "data/boltz2/sci5/CONJ135_native_sci5/CONJ135_native_sci5_0.csv",
    "data/boltz2/sci5/CONJ135_GCexchanged_sci5/run_context.json",
    "data/boltz2/sci5/CONJ135_GCexchanged_sci5/confidence_CONJ135_GCexchanged_sci5_model_0.json",
    "data/boltz2/sci5/CONJ135_GCexchanged_sci5/pae_CONJ135_GCexchanged_sci5_model_4.npz",
    "data/boltz2/sci5/CONJ135_GCexchanged_sci5/CONJ135_GCexchanged_sci5_model_0.pdb.gz",
    "data/boltz2/sci5/CONJ135_GCexchanged_sci5/CONJ135_GCexchanged_sci5_0.csv",
]

TEXT_FILES = [
    "MANUSCRIPT.md", "README.md", "NOTICE.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "terms_of_use.md", "inputs/README_inputs.md", "scripts/README.md", "scripts/07_verify_package.py",
    "scripts/01_analyze_af3_15models.py", "scripts/02_make_fig1_code_matrix.py",
    "scripts/03_make_fig2_apo_vs_dna.py", "scripts/04_make_fig3_clash_ranking_pos4_slip.py",
    "scripts/05_write_manuscript_md.py", "scripts/06_build_ko_pdf.py", "requirements.txt", ".gitignore",
    "docs/phase1-audit-2026-12-28.md",
    "scripts/analyze_boltz2_sensitivity.py", "scripts/08_make_fig4_boltz2_sensitivity.py",
    "data/boltz2/README.md",
]

SECRET_PATTERNS = {
    "github_token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b",
    "openai_sk": r"\bsk-[A-Za-z0-9]{20,}\b",
    "slack_token": r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b",
    "aws_key": r"\bAKIA[0-9A-Z]{16}\b",
    "zenodo_token": r"(?i)zenodo[_-]?token\s*[:=]\s*[A-Za-z0-9]{10,}",
    "phone_kr": r"(?:\+82[ -]?10[ -]?\d{3,4}[ -]?\d{4})|\b010[ -]?\d{4}[ -]?\d{4}\b",
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def package_files():
    """All regular files under PKG excluding .git/ and the manifest itself."""
    out = []
    for dp, dns, fns in os.walk(PKG):
        dns[:] = sorted(d for d in dns if d not in (".git", "__pycache__"))
        for fn in sorted(fns):
            if fn.endswith(".pyc"):
                continue
            rel = os.path.relpath(os.path.join(dp, fn), PKG).replace(os.sep, "/")
            if rel == "results/sha256_manifest.txt":
                continue
            out.append(rel)
    return sorted(out)


def write_manifest():
    lines = []
    for rel in package_files():
        lines.append(f"{sha256(os.path.join(PKG, rel))}  {rel}")
    p = os.path.join(PKG, "results", "sha256_manifest.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return len(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None, help="optional path (outside the repo) to write the JSON report")
    ap.add_argument("--write-manifest", action="store_true", help="(re)write results/sha256_manifest.txt before checking")
    args = ap.parse_args()

    if args.write_manifest:
        n = write_manifest()
        print(f"wrote results/sha256_manifest.txt ({n} files)")

    report = {"package": PKG, "update": UPDATE_TS, "checks": {}, "ok": True}

    # ---------- required files
    missing = [p for p in REQUIRED if not os.path.isfile(os.path.join(PKG, p))]
    report["checks"]["required_files"] = {"n_required": len(REQUIRED), "missing": missing, "ok": not missing}
    if missing:
        report["ok"] = False

    # ---------- figures
    figs = {}
    try:
        from PIL import Image
        for name in ["fig1_code_matrix_33of33", "fig2_apo_vs_dna_15models", "fig3_clash_ranking_pos4_slip",
                     "fig_boltz2_sensitivity"]:
            p = os.path.join(PKG, "figures", name + ".png")
            im = Image.open(p)
            dpi = im.info.get("dpi", (0, 0))
            figs[name] = {"pixels": im.size, "dpi": [round(float(dpi[0]), 2), round(float(dpi[1]), 2)],
                          "bytes": os.path.getsize(p), "png_ok": im.format == "PNG" and round(float(dpi[0])) == 300,
                          "pdf_bytes": os.path.getsize(os.path.join(PKG, "figures", name + ".pdf"))}
        figs_ok = all(v["png_ok"] and v["pdf_bytes"] > 20000 for v in figs.values())
    except Exception as e:  # noqa
        figs_ok = False
        figs["error"] = repr(e)
    report["checks"]["figures"] = {"figures": figs, "ok": figs_ok}
    if not figs_ok:
        report["ok"] = False

    # ---------- verified_numbers.json
    D = json.load(open(os.path.join(PKG, "results", "verified_numbers.json")))
    n_models = len(D["models"])
    conds = sorted(set(m["condition"] for m in D["models"]))
    ma_rows = D["af3_design"]["ma_template_rows_total"]
    n_tdirs = D["af3_design"]["n_template_dirs"]
    all_tf = D["af3_design"]["all_useStructureTemplate_false"]
    clash = D["clash_analysis"]
    rt = D["ranking_score_inversion"]
    p1 = D["phase1"]
    cmp_ng = D["comparisons"]["native_vs_gcex"]
    cmp_items = [k for k, v in cmp_ng.items() if isinstance(v, dict) and "range_a" in v]
    n_sep = sum(1 for k in cmp_items if cmp_ng[k]["complete_separation"])
    dv = D["delta_vs_apo"]
    inputs_ok = all(v.get("packaged_input_identical") and v.get("useStructureTemplate") is False
                    and v.get("protein_equals_array") and v.get("template_dir_present") is False
                    and v.get("dna_seqs_match") for v in D["input_checks"].values())
    unexec = D["af3_design"]["unexecuted"]["not_executed_inputs"]
    unexec_ok = len(unexec) == 3 and all(u.get("executed") is False for u in unexec)
    chain_ok = (D["chain_verification"].get("n_models_verified") == 15
                and D["chain_verification"].get("all_verified") is True
                and not any(v.get("rearranged") for v in D["chain_verification"]["rearrangement"].values()))
    bp_ok = (D["base_pairing"]["native"]["n_paired_wc_hbond_lt4A_range"] == [40.0, 40.0]
             and D["base_pairing"]["gcex"]["n_paired_wc_hbond_lt4A_range"] == [40.0, 40.0])
    slip_t = D["pos4_contact_slip"]["totals"]
    json_ok = (n_models == 15 and conds == ["apo", "gcex", "native"] and ma_rows == 0 and n_tdirs == 0 and all_tf
               and chain_ok and bp_ok
               and all(m["has_clash"] == 0.0 for m in D["models"])
               and clash["n_models_has_clash_0"] == 15 and clash["n_models_min_dist_lt2"] == 10
               and clash["n_models_min_dist_lt1_5"] == 9
               and clash["total_sub2_pairs"] == 143 and clash["total_sub15_pairs"] == 53
               and clash["by_condition"]["native"]["sub2_pairs_total"] == 121
               and clash["by_condition"]["gcex"]["sub2_pairs_total"] == 22
               and rt["apo_m0_ranking_score"] == 0.45
               and rt["max_by_condition"] == {"native": 0.4, "gcex": 0.37, "apo": 0.45}
               and rt["n_dna_models_beaten_by_apo_m0"] == 10
               and p1["matched_positions"] == 33 and p1["total_units"] == 33 and p1["total_loci"] == 7
               and p1["match_rate"] == 1.0
               and len(cmp_items) == 31 and n_sep == 0
               and abs(dv["plddt_protein_CA"]["native"] - 8.44) < 0.05
               and abs(dv["plddt_protein_CA"]["gcex"] - 9.72) < 0.05
               and abs(dv["pae_median_AA"]["native"] + 13.64) < 0.05
               and abs(dv["pae_median_AA"]["gcex"] + 13.56) < 0.05
               and slip_t["n_canonical_contact"] == 2 and slip_t["n_code_match_top_strand"] == 1
               and slip_t["n_code_match_contacted_base"] == 2
               and len(D["input_checks"]) == 3 and inputs_ok and unexec_ok
               and D["dna"]["native"]["third_bases_5to3"] == "GGCGC"
               and D["dna"]["gcex"]["third_bases_5to3"] == "CCGCG"
               and D["dna"]["native_third_bases_match_code"] is True
               and D["dna"]["gcex_third_bases_match_code"] is False
               and D["protein"]["sequence"].startswith("PQSNRKAVQQYTAAH")
               and len(D["protein"]["sequence"]) == 75)
    report["checks"]["verified_numbers"] = {
        "n_models": n_models, "conditions": conds, "n_conditions": len(conds),
        "ma_template_rows_total": ma_rows, "n_template_dirs": n_tdirs, "all_useStructureTemplate_false": all_tf,
        "chain_verified": D["chain_verification"].get("n_models_verified"),
        "chain_rearranged": any(v.get("rearranged") for v in D["chain_verification"]["rearrangement"].values()),
        "has_clash_zero_models": clash["n_models_has_clash_0"],
        "min_dist_lt2_models": clash["n_models_min_dist_lt2"],
        "min_dist_lt1_5_models": clash["n_models_min_dist_lt1_5"],
        "sub2_pairs_total": clash["total_sub2_pairs"], "sub15_pairs_total": clash["total_sub15_pairs"],
        "ranking_max": rt["max_by_condition"],
        "phase1_matched": [p1["matched_positions"], p1["total_units"], p1["total_loci"]],
        "n_compared_metrics": len(cmp_items), "n_complete_separation": n_sep,
        "delta_vs_apo_plddt_CA": dv["plddt_protein_CA"], "delta_vs_apo_pae_median_AA": dv["pae_median_AA"],
        "pos4_slip_totals": slip_t,
        "n_input_checks": len(D["input_checks"]), "inputs_ok": bool(inputs_ok), "unexecuted_ok": bool(unexec_ok),
        "base_pairing_40_40": bool(bp_ok),
        "ok": bool(json_ok)}
    if not json_ok:
        report["ok"] = False

    # ---------- v1.1.0 independent audit JSON + structural re-derivation (raw snapshots read-only)
    audit = json.load(open(os.path.join(PKG, "results", "independent_audit_v1_1_0.json")))
    F = json.load(open(os.path.join(PKG, "data", "phase1", "GCA_964271725.1_representative_families.json")))
    L16 = json.load(open(os.path.join(PKG, "data", "phase1", "GCA_964271725.1_array_loci_analysis.json")))
    BP = json.load(open(os.path.join(PKG, "data", "phase1", "GCA_977969895.1_array_families.json")))
    # P-anchored filter: 16 -> 14 (2 non-P-anchored 3-unit candidates)
    non_p = []
    for x in L16:
        # reconstruct ORF protein array units from the recorded units; check any 15-aa phase with >=3 consecutive P starts
        seq = ''.join(x['units'])
        p_anchor = False
        for off in range(15):
            run = 0; best = 0
            for k in range(off, len(seq) - 14, 15):
                if seq[k] == 'P':
                    run += 1; best = max(best, run)
                else:
                    run = 0
            if best >= 3:
                p_anchor = True; break
        if not p_anchor:
            non_p.append(x['orf'])
    # Thr7 exception cases
    ed_units = [u for d in F.values() for u in d['units']]
    bp_units = [u for x in BP for u in x['units']]
    thr7_ed = sum(1 for u in ed_units if u[3] == 'N' and u[6] == 'T')
    thr7_bp = sum(1 for u in bp_units if u[3] == 'N' and u[6] == 'T')
    # dedup 24/24: remove identical copy FamA_2 and FamB_2
    dedup_fams = ['FamA_1', 'FamC', 'FamB_1', 'FamG', 'FamF']
    dedup_ok = sum(1 for f in dedup_fams for a, b in zip(F[f]['predicted_3rd_5to3'], F[f]['observed_3rd_5to3']) if a == b)
    dedup_n = sum(len(F[f]['predicted_3rd_5to3']) for f in dedup_fams)
    # direction/shift controls
    def score(transform):
        tot = dd = 0
        for fam, d in F.items():
            a, b = transform(d['predicted_3rd_5to3'], d['observed_3rd_5to3'])
            tot += sum(x == y for x, y in zip(a, b))
        for fam in dedup_fams:
            d = F[fam]
            a, b = transform(d['predicted_3rd_5to3'], d['observed_3rd_5to3'])
            dd += sum(x == y for x, y in zip(a, b))
        return tot, dd
    orig = score(lambda p, o: (p, o))
    rev = score(lambda p, o: (p, o[::-1]))
    l1 = score(lambda p, o: (p, o[1:] + o[:1]))
    r1 = score(lambda p, o: (p, o[-1:] + o[:-1]))
    # CT list 4/7 full matches
    byorf = {x['orf']: x for x in L16}
    ct_matches = [fam for fam, d in F.items() if any(ct[2] == d['array'] for ct in byorf.get(d['orf'], {}).get('ct_arrays_10kb', []))]
    # units differ from initial cut 7/7: compare recorded initial units tuple to final units
    units_differ = sum(1 for fam, d in F.items() if byorf.get(d['orf'], {}).get('units') != d['units'])
    # B. piniaria palindrome + counts
    bp_pred = audit['bpiniaria']['representative_predicted']
    bp_pal = bp_pred == bp_pred[::-1]
    audit_ok = (
        len(L16) == 16 and len(non_p) == 2 and len(F) == 7
        and audit['positions_original'] == 33 and audit['positions_after_dedup'] == 24
        and audit['duplicated_positions'] == 9 and abs(audit['duplicated_percent'] - 27.3) < 0.01
        and dedup_n == 24 and dedup_ok == 24
        and len(ed_units) == 33 and len(bp_units) == 115
        and thr7_ed == 0 and thr7_bp == 0
        and audit['thr7_exception_audit']['edisa_exception_cases'] == 0
        and audit['thr7_exception_audit']['bpiniaria_exception_cases'] == 0
        and orig == (33, 24) and rev == (15, 10) and l1 == (11, 8) and r1 == (11, 8)
        and sorted(ct_matches) == ['FamA_1', 'FamA_2', 'FamB_1', 'FamB_2']
        and units_differ == 7
        and bp_pal is True and len(BP) == 18
        and audit['bpiniaria']['dedup_same_length_orfs'] == 5
        and audit['chance_models']['length_and_G_count_full_array_swap_p'] == 0.25
        and audit['verdict']['coinheritance_exclusion'].startswith('failed')
        and audit['n_eff_sensitivity']['identical_copies_only_complete_correlation'] == 21.35
        and audit['n_eff_sensitivity']['within_family_extra_correlation_0.5'] == 7.51
        and audit['n_eff_sensitivity']['family_as_one_event'] == 4.56
        and audit['n_eff_sensitivity']['common_evolutionary_branch_model_range'] == [1.56, 2.34]
        and audit['terminology_v1_1_0']['ranking_score_formula'] == '0.8*ipTM + 0.2*pTM + 0.5*fraction_disordered - 100*has_clash'
    )
    report["checks"]["v1_1_0_audit"] = {
        "array_loci_entries": len(L16), "non_P_anchored": non_p, "p_anchored": len(L16) - len(non_p),
        "families": len(F), "edisa_units": len(ed_units), "bpiniaria_units": len(bp_units),
        "thr7_edisa": thr7_ed, "thr7_bpiniaria": thr7_bp,
        "dedup_positions": [dedup_ok, dedup_n],
        "controls_original_rev_left1_right1": [orig, rev, l1, r1],
        "ct_full_matches": sorted(ct_matches), "units_differ_count": units_differ,
        "bpiniaria_palindrome": bool(bp_pal), "ok": bool(audit_ok)}
    if not audit_ok:
        report["ok"] = False

    # ---------- v1.2.0 Boltz-2 cross-engine sensitivity JSON + raw provenance
    B2 = json.load(open(os.path.join(PKG, "results", "boltz2_sensitivity_v1_2_0.json")))
    b2m = B2["models"]
    b2s = B2["summary"]
    b2ce = B2["cross_engine"]
    b2th = B2["threshold_counts"]
    b2dv = B2["direction_verification"]
    b2runs = B2["engine"]["runs"]
    b2_native = [m for m in b2m if m["condition"] == "native"]
    b2_gcex = [m for m in b2m if m["condition"] == "gcex"]
    prov_bad = []
    for cond, files in B2["provenance"].items():
        job = b2runs[cond]["job"]
        for fn, h in files.items():
            p = os.path.join(PKG, "data", "boltz2", "sci5", job, fn)
            if not os.path.isfile(p) or sha256(p) != h:
                prov_bad.append(f"{cond}/{fn}")
    mono_ok = all(ms[i]["confidence_score"] >= ms[i + 1]["confidence_score"]
                  for ms in (b2_native, b2_gcex) for i in range(4))
    n_b2_files = sum(len(fs) for _, _, fs in os.walk(os.path.join(PKG, "data", "boltz2")))
    b2_ok = (
        len(b2m) == 10 and len(b2_native) == 5 and len(b2_gcex) == 5 and not prov_bad and mono_ok
        and n_b2_files >= 60
        and abs(b2s["native"]["strand_avg_pair_iptm"]["median"] - 0.594) < 0.001
        and abs(b2s["gcex"]["strand_avg_pair_iptm"]["median"] - 0.803) < 0.001
        and abs(b2s["native"]["mean_pae_A_rows"]["median"] - 14.29) < 0.01
        and abs(b2s["gcex"]["mean_pae_A_rows"]["median"] - 7.38) < 0.01
        and abs(b2s["native"]["pae_min_strand_avg"]["median"] - 7.205) < 0.002
        and abs(b2s["gcex"]["pae_min_strand_avg"]["median"] - 3.155) < 0.002
        and abs(b2s["native"]["pae_min_block_global"]["median"] - 7.09) < 0.01
        and abs(b2s["gcex"]["pae_min_block_global"]["median"] - 3.06) < 0.01
        and sum(m["contacts_lt2"] for m in b2m) == 0
        and round(b2ce["boltz2_clash_pooled"]["min_dist"][0], 2) == 2.40
        and round(b2ce["boltz2_clash_pooled"]["min_dist"][1], 2) == 2.44
        and b2ce["af3_clash_pooled"]["total_sub2_pairs"] == 143 and b2ce["af3_clash_pooled"]["n_models_min_lt2"] == 10
        and b2ce["boltz2_clash_pooled"]["n_models_min_lt2"] == 0 and b2ce["boltz2_clash_pooled"]["total_sub2_pairs"] == 0
        and abs(b2s["native"]["plddt_CA_mean"]["median"] - 41.1) < 0.2
        and abs(b2s["gcex"]["plddt_CA_mean"]["median"] - 44.4) < 0.2
        and b2th["rounded_3dp_as_tabulated"]["ge_0.75"]["native_n"] == 2 and b2th["rounded_3dp_as_tabulated"]["ge_0.75"]["gcex_n"] == 5
        and b2th["rounded_3dp_as_tabulated"]["ge_0.80"]["native_n"] == 2 and b2th["rounded_3dp_as_tabulated"]["ge_0.80"]["gcex_n"] == 3
        and b2th["rounded_3dp_as_tabulated"]["ge_0.82"]["native_n"] == 2 and b2th["rounded_3dp_as_tabulated"]["ge_0.82"]["gcex_n"] == 1
        and b2th["exact"]["ge_0.82"]["native_n"] == 1 and b2th["exact"]["ge_0.82"]["gcex_n"] == 1
        and b2dv["empirical_iptm_ordinal"]["match_B_pair"] == 10 and b2dv["empirical_iptm_ordinal"]["match_C_pair"] == 10
        and b2dv["empirical_pae_contact_proxy"]["pae_01_close_to_A_B_block"] == 10
        and b2dv["empirical_pae_contact_proxy"]["pae_02_close_to_A_C_block"] == 10
        and all(r["run_params"]["step_scale"] == 1.638 and r["run_params"]["use_potentials"] is True
                and r["run_params"]["diffusion_samples"] == 5 and r["run_params"]["recycling_steps"] == 5
                for r in b2runs.values())
    )
    report["checks"]["v1_2_0_boltz2"] = {
        "n_models": len(b2m), "n_native": len(b2_native), "n_gcex": len(b2_gcex),
        "provenance_mismatch": prov_bad, "confidence_score_monotone": mono_ok, "data_boltz2_files": n_b2_files,
        "median_strand_avg_pair_iptm": [b2s["native"]["strand_avg_pair_iptm"]["median"], b2s["gcex"]["strand_avg_pair_iptm"]["median"]],
        "median_mean_pae_A_rows": [b2s["native"]["mean_pae_A_rows"]["median"], b2s["gcex"]["mean_pae_A_rows"]["median"]],
        "median_pae_min_strand_avg": [b2s["native"]["pae_min_strand_avg"]["median"], b2s["gcex"]["pae_min_strand_avg"]["median"]],
        "median_pae_min_block_global": [b2s["native"]["pae_min_block_global"]["median"], b2s["gcex"]["pae_min_block_global"]["median"]],
        "thresholds_ge_0.75_0.80_0.82_3dp": [[b2th["rounded_3dp_as_tabulated"][k]["native_n"], b2th["rounded_3dp_as_tabulated"][k]["gcex_n"]]
                                              for k in ("ge_0.75", "ge_0.80", "ge_0.82")],
        "direction_iptm_match": [b2dv["empirical_iptm_ordinal"]["match_B_pair"], b2dv["empirical_iptm_ordinal"]["match_C_pair"]],
        "direction_pae_proxy_match": [b2dv["empirical_pae_contact_proxy"]["pae_01_close_to_A_B_block"], b2dv["empirical_pae_contact_proxy"]["pae_02_close_to_A_C_block"]],
        "clash_pooled_boltz2": b2ce["boltz2_clash_pooled"], "clash_pooled_af3": b2ce["af3_clash_pooled"],
        "ok": bool(b2_ok)}
    if not b2_ok:
        report["ok"] = False

    # ---------- PDF
    import pymupdf
    pdf_path = os.path.join(PKG, "MANUSCRIPT_KO.pdf")
    doc = pymupdf.open(pdf_path)
    pages = doc.page_count
    W, H = doc[0].rect.width, doc[0].rect.height
    full_text = []
    stamp_pages = 0
    margin_bad = []
    glyph_missing = {}
    fonts_needed = {}
    for f in os.listdir(FONT_DIR):
        if f.startswith("Noto") and f.endswith(".ttf") and "KR" in f:
            cm = set(TTFont(os.path.join(FONT_DIR, f)).getBestCmap().keys())
            fonts_needed[f[:-4]] = cm
    for i, page in enumerate(doc):
        t = page.get_text()
        full_text.append(t)
        if STAMP in t:
            stamp_pages += 1
        for b in page.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x0 < 38 or x1 > W - 38 or y0 < 28 or y1 > H - 24:
                margin_bad.append({"page": i + 1, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)],
                                   "text": b[4][:40]})
        d = page.get_text("dict")
        for blk in d["blocks"]:
            for line in blk.get("lines", []):
                for span in line.get("spans", []):
                    fname = span["font"].split("+")[-1]
                    cm = fonts_needed.get(fname)
                    for ch in span["text"]:
                        if ch in "\n\r\t \u00a0":
                            continue
                        if ord(ch) == 0 or ch == "\ufffd" or (cm is not None and ord(ch) not in cm):
                            key = f"{fname}: U+{ord(ch):04X}"
                            glyph_missing[key] = glyph_missing.get(key, 0) + 1
    pdf_text = "\n".join(full_text)
    forbidden_hits = {s: pdf_text.count(s) for s in PDF_FORBIDDEN + V12_FORBIDDEN}
    missing_phrases = [p for p in V11_PDF_PHRASES + V12_PDF_PHRASES if p not in pdf_text]
    pdf_ok = (stamp_pages == pages and not margin_bad and not glyph_missing
              and all(v == 0 for v in forbidden_hits.values()) and "\x00" not in pdf_text
              and not missing_phrases)
    report["checks"]["pdf"] = {
        "path": os.path.relpath(pdf_path, PKG), "pages": pages, "bytes": os.path.getsize(pdf_path),
        "sha256": sha256(pdf_path), "update_stamp_pages": f"{stamp_pages}/{pages}",
        "stamp_string": STAMP,
        "margin_out_of_bounds_blocks": len(margin_bad), "margin_examples": margin_bad[:5],
        "glyph_missing": glyph_missing, "forbidden_hits": forbidden_hits, "nul_chars": pdf_text.count("\x00"),
        "v1_1_0_phrases_missing": [p for p in V11_PDF_PHRASES if p not in pdf_text],
        "v1_2_0_phrases_missing": [p for p in V12_PDF_PHRASES if p not in pdf_text],
        "first_page_title_snippet": full_text[0][:180].replace("\n", " "), "ok": bool(pdf_ok)}
    if not pdf_ok:
        report["ok"] = False

    # ---------- text files: stamp, forbidden, secrets
    text_report = {}
    all_text_for_secret = [pdf_text]
    for rel in TEXT_FILES:
        p = os.path.join(PKG, rel)
        if not os.path.isfile(p):
            continue
        t = open(p, errors="replace").read()
        if rel != "scripts/07_verify_package.py":
            all_text_for_secret.append(t)
        fh = {s: t.count(s) for s in FORBIDDEN}
        if rel in V11_DOCS:
            fh[_CONTRA] = t.count(_CONTRA)
            fh[_MOSUN] = t.count(_MOSUN)
        if rel in V12_DOCS:
            for s in V12_FORBIDDEN:
                fh[s] = t.count(s)
        must_stamp = rel in ("README.md", "MANUSCRIPT.md")
        text_report[rel] = {"forbidden": fh, "has_stamp": STAMP in t, "stamp_required": must_stamp,
                            "forbidden_ok": all(v == 0 for v in fh.values()),
                            "stamp_ok": (STAMP in t) if must_stamp else True}
    text_ok = all(v["forbidden_ok"] and v["stamp_ok"] for v in text_report.values())
    report["checks"]["text_files"] = {"files": text_report, "ok": bool(text_ok)}
    if not text_ok:
        report["ok"] = False

    secret_hits = {}
    blob = "\n".join(all_text_for_secret)
    for name, pat in SECRET_PATTERNS.items():
        hits = re.findall(pat, blob)
        if hits:
            secret_hits[name] = len(hits)
    report["checks"]["secrets_scan"] = {"patterns": list(SECRET_PATTERNS), "hits": secret_hits, "ok": not secret_hits}
    if secret_hits:
        report["ok"] = False

    # ---------- sha256 manifest
    man_path = os.path.join(PKG, "results", "sha256_manifest.txt")
    man_ok = os.path.isfile(man_path)
    man_info = {"n_listed": 0, "n_files": 0, "missing_from_manifest": [], "hash_mismatch": [], "extra_in_manifest": []}
    if man_ok:
        listed = {}
        for line in open(man_path, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line:
                continue
            h, rel = line.split("  ", 1)
            listed[rel] = h
        actual = package_files()
        man_info["n_listed"] = len(listed)
        man_info["n_files"] = len(actual)
        man_info["missing_from_manifest"] = [r for r in actual if r not in listed]
        man_info["extra_in_manifest"] = [r for r in listed if r not in actual]
        mism = []
        for rel in actual:
            if rel in listed and sha256(os.path.join(PKG, rel)) != listed[rel]:
                mism.append(rel)
        man_info["hash_mismatch"] = mism
        man_ok = (not man_info["missing_from_manifest"] and not man_info["extra_in_manifest"] and not mism)
    report["checks"]["sha256_manifest"] = {**man_info, "ok": bool(man_ok)}
    if not man_ok:
        report["ok"] = False

    # ---------- git
    git_dir = os.path.join(PKG, ".git")
    git_report = {}
    if os.path.isdir(git_dir):
        def g(*a):
            return subprocess.run(["git", "-C", PKG, *a], capture_output=True, text=True).stdout.strip()
        commits = g("rev-list", "--count", "HEAD")
        sha = g("rev-parse", "HEAD")
        status = g("status", "--porcelain")
        tracked = g("ls-files").splitlines()
        git_report = {"repo": True, "n_commits": int(commits) if commits.isdigit() else commits, "HEAD": sha,
                      "status_clean": status == "", "tracked_files": len(tracked),
                      "branch": g("rev-parse", "--abbrev-ref", "HEAD")}
        git_ok = git_report["status_clean"] and git_report["n_commits"] >= 2
    else:
        git_report = {"repo": False, "note": "no .git yet (commit after verification)"}
        git_ok = True
    report["checks"]["git"] = {**git_report, "ok": bool(git_ok)}
    if not git_ok:
        report["ok"] = False

    # ---------- print summary
    print("=" * 78)
    print("PACKAGE VERIFICATION —", PKG)
    print("=" * 78)
    print(f"overall: {'PASS' if report['ok'] else 'FAIL'}")
    for k, v in report["checks"].items():
        print(f"  [{'ok' if v.get('ok') else 'FAIL'}] {k}")
    p = report["checks"]["pdf"]
    print(f"\nPDF: pages={p['pages']} bytes={p['bytes']} sha256={p['sha256']}")
    print(f"     stamp {p['update_stamp_pages']} | margin violations {p['margin_out_of_bounds_blocks']} | glyph missing {len(p['glyph_missing'])} | forbidden {p['forbidden_hits']}")
    j = report["checks"]["verified_numbers"]
    print(f"JSON: models={j['n_models']} conditions={j['n_conditions']} ma_template={j['ma_template_rows_total']} "
          f"template_dirs={j['n_template_dirs']} chain_verified={j['chain_verified']} has_clash0={j['has_clash_zero_models']}/15 "
          f"min<2A={j['min_dist_lt2_models']}/10 min<1.5A={j['min_dist_lt1_5_models']}/10 sub2={j['sub2_pairs_total']} "
          f"sub1.5={j['sub15_pairs_total']} rankmax={j['ranking_max']}")
    print(f"      phase1 {j['phase1_matched']} | compared={j['n_compared_metrics']} sep={j['n_complete_separation']} | "
          f"dCA={j['delta_vs_apo_plddt_CA']} dPAE={j['delta_vs_apo_pae_median_AA']} | slip={j['pos4_slip_totals']}")
    print("TEXT:", {k: v["forbidden"] for k, v in text_report.items() if any(v["forbidden"].values())} or "forbidden 0 in all scanned text files")
    print("SECRETS:", secret_hits or "0 hits")
    print("MANIFEST:", f"{man_info['n_listed']} listed / {man_info['n_files']} files; mismatch={len(man_info['hash_mismatch'])} missing={len(man_info['missing_from_manifest'])} extra={len(man_info['extra_in_manifest'])}")
    print("GIT:", git_report)
    print("AUDIT v1.1.0:", report['checks'].get('v1_1_0_audit'))
    print("BOLTZ2 v1.2.0:", report['checks'].get('v1_2_0_boltz2'))
    print(f"FILES HASHED: {len(package_files())}")

    if args.out:
        with open(args.out, "w") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
        print("wrote", args.out)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
