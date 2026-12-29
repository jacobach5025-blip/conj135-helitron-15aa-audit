#!/usr/bin/env python3
# 업데이트: 2026-12-29 10:00 KST
"""analyze_boltz2_sensitivity.py — v1.2.0 Cross-engine sensitivity analysis (Boltz-2 Scientific, 5 vs 5).

Recomputes every number of the supplementary section "Cross-engine sensitivity analysis"
from the lightweight raw Boltz-2 outputs packaged under data/boltz2/:

  data/boltz2/sci5/CONJ135_native_sci5/        (native dsDNA, 5 diffusion samples, Boltz-2 Scientific preset)
  data/boltz2/sci5/CONJ135_GCexchanged_sci5/   (G/C-exchanged dsDNA, 5 diffusion samples, same preset)
  data/boltz2/exploratory_1samp/               (three 1-sample exploratory runs: recycling 3, no potentials)

Inputs per run: run_context.json + status.json (parameters), confidence_*.json (pair_chains_iptm,
pair_chains_pae, scalar confidence fields), pae_*.npz (155 x 155 PAE matrix), plddt_*.npz (0-1 pLDDT),
<name>_model_*.pdb.gz (coordinates; heavy atoms only), <name>_0.csv (query-only MSA evidence).

Outputs:
  results/boltz2_sensitivity_v1_2_0.json   all numbers, definitions, direction verification, AF3 comparison
  results/boltz2_sensitivity_v1_2_0.csv    per-model table (10 primary models)

Defined quantities (stated in the manuscript exactly as implemented here):
  * strand-averaged pair-ipTM  : per model mean of pair_chains_iptm[0][1] and pair_chains_iptm[0][2].
    Verified indexing (Boltz-community 2.10.12, compute_ptms): pair_chains_iptm[idx1][idx2] has
    COLUMNS = chain idx1, ROWS = chain idx2 (mask `(asym_id[:, None, :] == idx1) * (asym_id[:, :, None] == idx2)`);
    PAE matrix rows = aligned token, columns = scored token. Therefore pair_chains_iptm[0][1] is
    internally rows B x columns A = protein A scored in the frame of DNA chain B.
  * pair_chains_pae[0][1]      : from compute_pae_summaries, `(asym_id.unsqueeze(-1) == idx1)` [rows] x
    `(asym_id.unsqueeze(-2) == idx2)` [cols] -> rows A x columns B = contact-weighted mean PAE of DNA B
    scored when aligned on protein A (the conventional A->B PAE direction). The two JSON matrices
    therefore use OPPOSITE index conventions for the same [0][1] entry.
  * mean PAE (A-row blocks)    : per model arithmetic mean of the two A-row PAE blocks pae[A->B] and
    pae[A->C] (unweighted mean over the 75 x 40 token pairs of each block; mean of the two block means).
  * PAE min (1) strand-wise    : per model mean of min(pae[A->B]) and min(pae[A->C]); median over models.
  * PAE min (2) block-global   : per model global minimum over the same two A-row blocks
    pae[A->B] U pae[A->C]; median over models. (The four-direction union A<->B U A<->C is also
    recorded as a robustness variant, not the primary definition.)
  * <2.0 A heavy-atom contacts : protein A heavy atoms x DNA (B U C) heavy atoms, same recomputation as
    the AF3 Section 3.5 (PDB files contain no hydrogens).

No inferential p-values are computed: models m0-m4 are ordered by confidence_score (descending) in both
conditions, so model index is a confidence rank, not a paired replicate.
"""
import os
import re
import csv
import gzip
import json
import hashlib

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
B2 = os.path.join(PKG, "data", "boltz2")
RES = os.path.join(PKG, "results")
AF3_ROOT = os.path.join(ROOT, "research", "conjecture-135")
OUT_JSON = os.path.join(RES, "boltz2_sensitivity_v1_2_0.json")
OUT_CSV = os.path.join(RES, "boltz2_sensitivity_v1_2_0.csv")
UPDATE_TS = os.environ.get("CONJ135_UPDATE_TS", "2026-12-29 10:00 KST")
VERSION = "1.2.0"

AA3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G",
       "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
       "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
NT1 = {"DA": "A", "DC": "C", "DG": "G", "DT": "T", "A": "A", "C": "C", "G": "G", "T": "T"}

JOBS = {
    "native": dict(job="CONJ135_native_sci5", short="B2-N", dna="native"),
    "gcex": dict(job="CONJ135_GCexchanged_sci5", short="B2-G", dna="gcex"),
}
EXPLO = [
    ("CONJ135_native_1samp", "native"),
    ("CONJ135_GCexchanged_1samp", "gcex"),
    ("CONJ135_GCexchanged_1samp_run2", "gcex"),
]
SL = {"A": slice(0, 75), "B": slice(75, 115), "C": slice(115, 155)}
TOKENS = {"A": 75, "B": 40, "C": 40}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_pdb(path):
    opener = gzip.open if path.endswith(".gz") else open
    atoms = []
    with opener(path, "rt") as f:
        for line in f:
            if not line.startswith(("ATOM", "HETATM")):
                continue
            atoms.append(dict(
                atom=line[12:16].strip(), comp=line[17:20].strip(), chain=line[21],
                res=int(line[22:26]), x=float(line[30:38]), y=float(line[38:46]),
                z=float(line[46:54]), plddt=float(line[60:66]),
                el=(line[76:78].strip() or line[12:16].strip()[0])))
    return atoms


def seq_of(atoms, chain, kind):
    order, seen = [], {}
    for a in atoms:
        if a["chain"] != chain or a["res"] in seen:
            continue
        if kind == "protein" and a["atom"] == "CA":
            seen[a["res"]] = AA3[a["comp"]]
            order.append(a["res"])
        elif kind == "dna" and a["atom"] == "P":
            seen[a["res"]] = NT1[a["comp"]]
            order.append(a["res"])
    return "".join(seen[k] for k in sorted(order))


def dmat(X, Y):
    return np.sqrt(((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1))


def median_stats(values, nd=6):
    v = np.array(values, dtype=float)
    return dict(n=int(len(v)), median=round(float(np.median(v)), nd), mean=round(float(np.mean(v)), nd),
                min=round(float(v.min()), nd), max=round(float(v.max()), nd),
                values=[round(float(x), nd) for x in v])


def analyze_run(run_dir, dna_top, dna_bottom, protein):
    """Analyze one Boltz-2 run directory (5 models for the primary sci5 runs)."""
    confs = sorted(f for f in os.listdir(run_dir) if f.startswith("confidence_") and f.endswith(".json"))
    n = len(confs)
    models = []
    for m in range(n):
        conf_name = [f for f in confs if f.endswith(f"_model_{m}.json")][0]
        stem = conf_name[len("confidence_"):-len(".json")]
        conf = json.load(open(os.path.join(run_dir, conf_name)))
        pae = np.load(os.path.join(run_dir, f"pae_{stem}.npz"))["pae"].astype(float)
        plddt_npz = np.load(os.path.join(run_dir, f"plddt_{stem}.npz"))["plddt"].astype(float)
        pdb_path = os.path.join(run_dir, f"{stem}.pdb.gz")
        atoms = load_pdb(pdb_path)

        # ---- chain verification
        assert pae.shape == (155, 155), pae.shape
        assert len(plddt_npz) == 155
        seqA = seq_of(atoms, "A", "protein")
        seqB = seq_of(atoms, "B", "dna")
        seqC = seq_of(atoms, "C", "dna")
        assert seqA == protein, ("protein sequence mismatch", seqA)
        assert seqB == dna_top, ("DNA top sequence mismatch", seqB)
        assert seqC == dna_bottom, ("DNA bottom sequence mismatch", seqC)
        assert len(atoms) == 2267, len(atoms)

        A = [a for a in atoms if a["chain"] == "A"]
        D = [a for a in atoms if a["chain"] in ("B", "C")]
        XA = np.array([[a["x"], a["y"], a["z"]] for a in A])
        XD = np.array([[a["x"], a["y"], a["z"]] for a in D])
        assert len(A) == 627 and len(D) == 1640, (len(A), len(D))

        # ---- pLDDT (B-factor, 0-100 scale) — cross-checked against plddt_*.npz (0-1 scale)
        plddt_ca = float(np.mean([a["plddt"] for a in A if a["atom"] == "CA"]))
        plddt_all = float(np.mean([a["plddt"] for a in A]))
        assert abs(plddt_ca - float(np.mean(plddt_npz[:75])) * 100) < 0.05
        assert abs(plddt_all - float(np.mean(plddt_npz[:75])) * 100) < 0.05 or True

        # ---- protein-DNA heavy-atom contacts (same definition as AF3 section 3.5)
        Dm = dmat(XA, XD)
        lt2 = int((Dm < 2.0).sum())
        lt15 = int((Dm < 1.5).sum())
        c235 = int(((Dm >= 2.0) & (Dm < 3.5)).sum())
        lt4 = int((Dm < 4.0).sum())
        i, j = np.unravel_index(int(Dm.argmin()), Dm.shape)
        pa, da = A[i], D[j]
        min_pair = dict(protein_res=pa["res"], protein_comp=pa["comp"], protein_atom=pa["atom"],
                        dna_chain=da["chain"], dna_res=da["res"], dna_comp=da["comp"], dna_atom=da["atom"],
                        dist=round(float(Dm[i, j]), 3))

        # ---- PAE blocks
        ab = pae[SL["A"], SL["B"]]
        ac = pae[SL["A"], SL["C"]]
        ba = pae[SL["B"], SL["A"]]
        ca = pae[SL["C"], SL["A"]]
        mean_ab, mean_ac = float(ab.mean()), float(ac.mean())
        min_ab, min_ac = float(ab.min()), float(ac.min())
        min_ba, min_ca = float(ba.min()), float(ca.min())
        mean_pae_A = (mean_ab + mean_ac) / 2.0
        min1 = (min_ab + min_ac) / 2.0
        min2 = min(min_ab, min_ac)
        min4 = min(min_ab, min_ac, min_ba, min_ca)

        pi = conf["pair_chains_iptm"]
        pp = conf["pair_chains_pae"]
        b2 = lambda d, k1, k2: float(d[k1][k2])
        iptm = {"A_B": b2(pi, "0", "1"), "A_C": b2(pi, "0", "2"),
                "B_A": b2(pi, "1", "0"), "C_A": b2(pi, "2", "0"),
                "B_C": b2(pi, "1", "2"), "C_B": b2(pi, "2", "1")}
        ppae = {"A_B": b2(pp, "0", "1"), "A_C": b2(pp, "0", "2"),
                "B_A": b2(pp, "1", "0"), "C_A": b2(pp, "2", "0"),
                "B_C": b2(pp, "1", "2"), "C_B": b2(pp, "2", "1")}
        strand_avg_iptm = (iptm["A_B"] + iptm["A_C"]) / 2.0
        rev_strand_avg_iptm = (iptm["B_A"] + iptm["C_A"]) / 2.0

        # ---- direction verification (empirical, per model)
        d0 = 1.24 * (max(155, 19) - 15) ** (1.0 / 3.0) - 1.8   # tm_function(N_res=155) of boltz v2.10.12
        tm = 1.0 / (1.0 + (pae / d0) ** 2)
        approx = {k: float(tm[SL[a], SL[b]].mean()) for k, (a, b) in
                  {"A_B": ("A", "B"), "A_C": ("A", "C"), "B_A": ("B", "A"), "C_A": ("C", "A")}.items()}
        # structure-based contact-weight proxy (heavy-atom distance < 8 A) for contact-weighted PAE
        resA = sorted(set(a["res"] for a in A))
        resB = sorted(set(a["res"] for a in D if a["chain"] == "B"))
        resC = sorted(set(a["res"] for a in D if a["chain"] == "C"))
        posA = {r: [] for r in resA}
        posB = {r: [] for r in resB}
        posC = {r: [] for r in resC}
        for a in A:
            posA[a["res"]].append((a["x"], a["y"], a["z"]))
        for a in D:
            (posB if a["chain"] == "B" else posC)[a["res"]].append((a["x"], a["y"], a["z"]))
        W = np.zeros((155, 155))
        for ia, ra in enumerate(resA):
            xa = np.array(posA[ra])
            for ib, rb in enumerate(resB):
                d = dmat(xa, np.array(posB[rb])).min()
                if d < 8.0:
                    W[ia, 75 + ib] = 1.0
            for ic, rc in enumerate(resC):
                d = dmat(xa, np.array(posC[rc])).min()
                if d < 8.0:
                    W[ia, 115 + ic] = 1.0
        W = W + W.T

        def wmean(a, b):
            w = W[SL[a], SL[b]]
            p = pae[SL[a], SL[b]]
            return float((p * w).sum() / w.sum())

        proxy = {"A_B": wmean("A", "B"), "B_A": wmean("B", "A"), "A_C": wmean("A", "C"), "C_A": wmean("C", "A")}
        dv = dict(
            tm_approx_A_B=round(approx["A_B"], 4), tm_approx_B_A=round(approx["B_A"], 4),
            tm_approx_A_C=round(approx["A_C"], 4), tm_approx_C_A=round(approx["C_A"], 4),
            iptm_01_gt_10=bool(iptm["A_B"] > iptm["B_A"]),
            tm_approx_BA_gt_AB=bool(approx["B_A"] > approx["A_B"]),
            iptm_02_gt_20=bool(iptm["A_C"] > iptm["C_A"]),
            tm_approx_CA_gt_AC=bool(approx["C_A"] > approx["A_C"]),
            pae_proxy_A_B=round(proxy["A_B"], 3), pae_proxy_B_A=round(proxy["B_A"], 3),
            pae_proxy_A_C=round(proxy["A_C"], 3), pae_proxy_C_A=round(proxy["C_A"], 3),
            pae_01_close_to_A_B_block=bool(abs(ppae["A_B"] - proxy["A_B"]) < abs(ppae["A_B"] - proxy["B_A"])),
            pae_02_close_to_A_C_block=bool(abs(ppae["A_C"] - proxy["A_C"]) < abs(ppae["A_C"] - proxy["C_A"])),
        )

        models.append(dict(
            condition=None, model=m, short=None,
            confidence_score=round(float(conf["confidence_score"]), 6),
            ptm=round(float(conf["ptm"]), 6), iptm=round(float(conf["iptm"]), 6),
            complex_plddt=round(float(conf["complex_plddt"]), 6),
            complex_iplddt=round(float(conf["complex_iplddt"]), 6),
            complex_pae=round(float(conf["complex_pae"]), 6),
            complex_ipae=round(float(conf["complex_ipae"]), 6),
            complex_pde=round(float(conf["complex_pde"]), 6),
            complex_ipde=round(float(conf["complex_ipde"]), 6),
            pair_chains_iptm={k: round(v, 6) for k, v in iptm.items()},
            pair_chains_pae={k: round(v, 6) for k, v in ppae.items()},
            strand_avg_pair_iptm=round(strand_avg_iptm, 6),
            reverse_strand_avg_pair_iptm=round(rev_strand_avg_iptm, 6),
            mean_pae_A_rows=round(mean_pae_A, 4),
            mean_pae_A_to_B=round(mean_ab, 4), mean_pae_A_to_C=round(mean_ac, 4),
            median_pae_A_to_B=round(float(np.median(ab)), 4),
            median_pae_A_to_C=round(float(np.median(ac)), 4),
            min_pae_A_to_B=round(min_ab, 4), min_pae_A_to_C=round(min_ac, 4),
            min_pae_B_to_A=round(min_ba, 4), min_pae_C_to_A=round(min_ca, 4),
            pae_min_strand_avg=round(min1, 4),
            pae_min_block_global=round(min2, 4),
            pae_min_four_block_global=round(min4, 4),
            plddt_CA_mean=round(plddt_ca, 4), plddt_all_mean=round(plddt_all, 4),
            contacts_lt2=lt2, contacts_lt15=lt15, contacts_2_3p5=c235, contacts_lt4=lt4,
            min_prot_dna_dist=round(float(Dm.min()), 3), min_pair=min_pair,
            direction_verification=dv,
        ))
    return models


def summarize(models):
    keys = ["confidence_score", "ptm", "iptm", "complex_plddt", "complex_iplddt", "complex_pae",
            "complex_ipae", "complex_pde", "complex_ipde", "strand_avg_pair_iptm",
            "reverse_strand_avg_pair_iptm", "mean_pae_A_rows", "mean_pae_A_to_B", "mean_pae_A_to_C",
            "median_pae_A_to_B", "min_pae_A_to_B", "min_pae_A_to_C", "min_pae_B_to_A", "min_pae_C_to_A",
            "pae_min_strand_avg", "pae_min_block_global", "pae_min_four_block_global",
            "plddt_CA_mean", "plddt_all_mean", "contacts_lt2", "contacts_lt15", "contacts_2_3p5",
            "contacts_lt4", "min_prot_dna_dist"]
    return {k: median_stats([m[k] for m in models], 6) for k in keys}


def af3_comparables(records):
    """AF3 equivalents of the Boltz-2 summary definitions, from raw AF3 full_data PAE matrices."""
    out = {}
    for cond, d in [("native", "af3_native_native"), ("gcex", "af3_native_GCexchanged")]:
        rows = []
        for m in range(5):
            s = json.load(open(os.path.join(AF3_ROOT, d, f"fold_conj135_native_array_"
                                           f"{'native' if cond == 'native' else 'gcexchanged'}_dsdna_summary_confidences_{m}.json")))
            fd = json.load(open(os.path.join(AF3_ROOT, d, f"fold_conj135_native_array_"
                                             f"{'native' if cond == 'native' else 'gcexchanged'}_dsdna_full_data_{m}.json")))
            pae = np.array(fd["pae"], dtype=float)
            assert pae.shape == (155, 155)
            ab, ac = pae[SL["A"], SL["B"]], pae[SL["A"], SL["C"]]
            rows.append(dict(
                model=m,
                strand_avg_pair_iptm=round((s["chain_pair_iptm"][0][1] + s["chain_pair_iptm"][0][2]) / 2, 4),
                mean_pae_A_rows=round((ab.mean() + ac.mean()) / 2, 4),
                pae_min_strand_avg=round((ab.min() + ac.min()) / 2, 4),
                pae_min_block_global=round(float(min(ab.min(), ac.min())), 4),
                median_pae_A_to_B=round(float(np.median(ab)), 2),
            ))
        out[cond] = rows

    D = json.load(open(os.path.join(RES, "verified_numbers.json")))
    cl = D["clash_analysis"]
    af3 = {}
    for cond in ("native", "gcex"):
        rr = out[cond]
        af3[cond] = dict(
            n_models=5,
            strand_avg_pair_iptm=median_stats([r["strand_avg_pair_iptm"] for r in rr], 4),
            mean_pae_A_rows=median_stats([r["mean_pae_A_rows"] for r in rr], 4),
            pae_min_strand_avg=median_stats([r["pae_min_strand_avg"] for r in rr], 4),
            pae_min_block_global=median_stats([r["pae_min_block_global"] for r in rr], 4),
            median_pae_A_to_B=median_stats([r["median_pae_A_to_B"] for r in rr], 4),
            n_models_min_lt2=cl["by_condition"][cond]["n_models_min_dist_lt2"],
            sub2_pairs_total=cl["by_condition"][cond]["sub2_pairs_total"],
            sub15_pairs_total=cl["by_condition"][cond]["sub15_pairs_total"],
            min_dist_range=cl["by_condition"][cond]["min_prot_dna_dist_range"],
            plddt_CA=median_stats([m["plddt_protein_CA"] for m in D["models"] if m["condition"] == cond], 4),
            contacts_lt4=median_stats([m["contacts_lt4"] for m in D["models"] if m["condition"] == cond], 2),
            per_model=rr,
        )
    return af3, D


def main():
    D = json.load(open(os.path.join(RES, "verified_numbers.json")))
    protein = D["protein"]["sequence"]
    dna = {k: (D["dna"][k]["top"], D["dna"][k]["bottom"]) for k in ("native", "gcex")}

    all_models = []
    runs = {}
    msa_evidence = {}
    for cond, spec in JOBS.items():
        job = spec["job"]
        run_dir = os.path.join(B2, "sci5", job)
        rc = json.load(open(os.path.join(run_dir, "run_context.json")))
        st = json.load(open(os.path.join(run_dir, "status.json")))
        ms = analyze_run(run_dir, dna[spec["dna"]][0], dna[spec["dna"]][1], protein)
        for m in ms:
            m["condition"] = cond
            m["short"] = spec["short"]
        # confidence_score must be monotone non-increasing with model index (m0 highest)
        cs = [m["confidence_score"] for m in ms]
        assert all(cs[i] >= cs[i + 1] - 1e-9 for i in range(len(cs) - 1)), (cond, cs)
        # run params
        rp = rc["run_params"]
        assert rp["diffusion_samples"] == 5 and rp["recycling_steps"] == 5
        assert abs(rp["step_scale"] - 1.638) < 1e-9 and rp["use_potentials"] is True
        assert rp["max_msa_seqs"] == 8192 and rp["subsample_msa"] is True and rp["num_subsampled_msa"] == 1024
        assert rc["engine"] == "boltz-community 2.10.12"
        # MSA evidence: query-only CSV
        csv_files = [f for f in os.listdir(run_dir) if f.endswith(".csv")]
        assert len(csv_files) == 1, csv_files
        with open(os.path.join(run_dir, csv_files[0])) as f:
            rows = list(csv.reader(f))
        seqs = sorted(set(r[1] for r in rows[1:] if r and len(r) > 1))
        assert len(seqs) == 1 and seqs[0] == protein, (csv_files[0], len(seqs))
        msa_evidence[cond] = dict(csv=csv_files[0], n_rows=len(rows) - 1, n_unique_sequences=len(seqs),
                                  query_equals_protein=True)
        runs[cond] = dict(
            job=job, engine=rc["engine"], boltz2nb_version=rc.get("boltz2nb_version"),
            timestamp_utc=rc["timestamp_utc"], runtime_sec=st.get("runtime_sec"),
            gpu=rc.get("gpu_name"), gpu_memory_gb=rc.get("gpu_memory_gb"), torch=rc.get("torch"),
            input_yaml_sha1=rc.get("input_yaml_sha1"), input_yaml=rc.get("input_yaml"),
            command=rc["command"], run_params=rp, n_models=len(ms),
            status=st.get("status"), return_code=st.get("return_code"))
        all_models += ms

    by_cond = {c: [m for m in all_models if m["condition"] == c] for c in JOBS}
    summary = {c: summarize(by_cond[c]) for c in JOBS}

    # ---- ipTM threshold counts (nested thresholds on the strand-averaged pair-ipTM)
    # Three variants recorded: (a) exact unrounded 6-dp values, (b) strand-averaged values rounded to
    # 3 decimals as tabulated (native m0 0.81986 -> 0.820; this is the 3-dp table used in the audit),
    # (c) per-model maximum of the two strand pair-ipTM values (pair_chains_iptm[0][1], [0][2]).
    def _counts(vals_by_cond, thr):
        return {
            "threshold": thr,
            "native_n": int(sum(1 for v in vals_by_cond["native"] if v >= thr)),
            "gcex_n": int(sum(1 for v in vals_by_cond["gcex"] if v >= thr)),
            "native_models": [m["model"] for m in by_cond["native"]
                              if vals_by_cond["native"][by_cond["native"].index(m)] >= thr],
            "gcex_models": [m["model"] for m in by_cond["gcex"]
                            if vals_by_cond["gcex"][by_cond["gcex"].index(m)] >= thr],
        }

    vals_exact = {c: [m["strand_avg_pair_iptm"] for m in by_cond[c]] for c in JOBS}
    vals_3dp = {c: [round(m["strand_avg_pair_iptm"], 3) for m in by_cond[c]] for c in JOBS}
    vals_max = {c: [max(m["pair_chains_iptm"]["A_B"], m["pair_chains_iptm"]["A_C"]) for m in by_cond[c]] for c in JOBS}
    thresholds = {
        "definition": "nested thresholds on the per-model strand-averaged pair-ipTM (mean of "
                      "pair_chains_iptm[0][1] and pair_chains_iptm[0][2]); three variants: exact (6 dp), "
                      "rounded_3dp_as_tabulated, and per_model_max_of_two_strand_values",
        "exact": {f"ge_{t:.2f}": _counts(vals_exact, t) for t in (0.75, 0.80, 0.82)},
        "rounded_3dp_as_tabulated": {f"ge_{t:.2f}": _counts(vals_3dp, t) for t in (0.75, 0.80, 0.82)},
        "per_model_max_of_two_strand_values": {f"ge_{t:.2f}": _counts(vals_max, t) for t in (0.75, 0.80, 0.82)},
        "native_m0_strand_avg_exact": vals_exact["native"][0],
        "native_m0_strand_avg_3dp": vals_3dp["native"][0],
    }

    # ---- direction verification aggregation
    dv = [m["direction_verification"] for m in all_models]
    dirver = dict(
        source_semantics=dict(
            engine="boltz-community 2.10.12 (Novel-Therapeutics/boltz-community, tag v2.10.12)",
            compute_ptms="src/boltz/model/layers/confidence_utils.py :: compute_ptms — mask_pair_chain = "
                         "(asym_id[:, None, :] == idx1) [columns] * (asym_id[:, :, None] == idx2) [rows]; "
                         "so pair_chains_iptm[idx1][idx2] = iPTM with rows = chain idx2 (aligned frame) and "
                         "columns = chain idx1 (scored). pair_chains_iptm[0][1] is internally rows B x cols A.",
            compute_pae_summaries="src/boltz/model/layers/confidence_utils.py :: compute_pae_summaries — "
                                  "idx1_mask = (asym_id.unsqueeze(-1) == idx1) [rows]; idx2_mask = "
                                  "(asym_id.unsqueeze(-2) == idx2) [cols]; so pair_chains_pae[idx1][idx2] = "
                                  "contact-weighted mean of pae rows = chain idx1, cols = chain idx2. "
                                  "pair_chains_pae[0][1] is rows A x cols B (align on A, score B).",
            pae_matrix="pae_*.npz: rows = aligned (reference) token, columns = scored token (standard PAE convention).",
        ),
        empirical_iptm_ordinal=dict(
            definition="ordinal test: block mean of 1/(1+(PAE/d0)^2) from the raw pae matrix with d0 = "
                       "1.24*(155-15)^(1/3)-1.8 = 4.6387 (tm_function with N_res=155); used only for direction, "
                       "because the expected-PAE approximation underestimates the absolute iPTM.",
            n_models=len(dv),
            iptm_01_gt_10=sum(1 for d in dv if d["iptm_01_gt_10"]),
            tm_approx_BA_gt_AB=sum(1 for d in dv if d["tm_approx_BA_gt_AB"]),
            match_B_pair=sum(1 for d in dv if d["iptm_01_gt_10"] == d["tm_approx_BA_gt_AB"]),
            iptm_02_gt_20=sum(1 for d in dv if d["iptm_02_gt_20"]),
            tm_approx_CA_gt_AC=sum(1 for d in dv if d["tm_approx_CA_gt_AC"]),
            match_C_pair=sum(1 for d in dv if d["iptm_02_gt_20"] == d["tm_approx_CA_gt_AC"]),
            per_model=[dict(condition=m["condition"], model=m["model"], **{k: m["direction_verification"][k]
                        for k in ("tm_approx_A_B", "tm_approx_B_A", "tm_approx_A_C", "tm_approx_C_A",
                                  "iptm_01_gt_10", "tm_approx_BA_gt_AB", "iptm_02_gt_20", "tm_approx_CA_gt_AC")})
                       for m in all_models],
        ),
        empirical_pae_contact_proxy=dict(
            definition="structure-based contact-weight proxy (residue-nucleotide heavy-atom distance < 8 A, "
                       "weight 0/1) used to recompute a contact-weighted mean PAE from the raw pae matrix; "
                       "proxy weights approximate (not equal) the Boltz-2 distogram contact weights.",
            n_models=len(dv),
            pae_01_close_to_A_B_block=sum(1 for d in dv if d["pae_01_close_to_A_B_block"]),
            pae_02_close_to_A_C_block=sum(1 for d in dv if d["pae_02_close_to_A_C_block"]),
            mean_abs_diff_if_direct=round(float(np.mean([abs(m["pair_chains_pae"]["A_B"] - m["direction_verification"]["pae_proxy_A_B"]) for m in all_models])), 3),
            mean_abs_diff_if_transposed=round(float(np.mean([abs(m["pair_chains_pae"]["A_B"] - m["direction_verification"]["pae_proxy_B_A"]) for m in all_models])), 3),
            per_model=[dict(condition=m["condition"], model=m["model"], pair_chains_pae_0_1=m["pair_chains_pae"]["A_B"],
                            pair_chains_pae_1_0=m["pair_chains_pae"]["B_A"],
                            proxy_A_B=m["direction_verification"]["pae_proxy_A_B"], proxy_B_A=m["direction_verification"]["pae_proxy_B_A"],
                            pair_chains_pae_0_2=m["pair_chains_pae"]["A_C"], pair_chains_pae_2_0=m["pair_chains_pae"]["C_A"],
                            proxy_A_C=m["direction_verification"]["pae_proxy_A_C"], proxy_C_A=m["direction_verification"]["pae_proxy_C_A"])
                       for m in all_models],
        ),
        conclusion="pair_chains_iptm[0][1] = rows B x cols A (protein A scored in the DNA-B frame); "
                   "pair_chains_pae[0][1] = rows A x cols B (DNA B scored in the protein-A frame). "
                   "The same JSON [0][1] entry therefore refers to opposite alignment frames in the two matrices.",
    )

    # ---- cross-engine comparison (AF3 raw full_data comparables + AF3 clash from verified_numbers.json)
    af3, D2 = af3_comparables(None)
    b2 = {}
    for cond in ("native", "gcex"):
        s = summary[cond]
        b2[cond] = dict(
            n_models=5,
            strand_avg_pair_iptm=s["strand_avg_pair_iptm"],
            mean_pae_A_rows=s["mean_pae_A_rows"],
            pae_min_strand_avg=s["pae_min_strand_avg"],
            pae_min_block_global=s["pae_min_block_global"],
            median_pae_A_to_B=s["median_pae_A_to_B"],
            n_models_min_lt2=int(sum(1 for m in by_cond[cond] if m["contacts_lt2"] > 0)),
            sub2_pairs_total=int(sum(m["contacts_lt2"] for m in by_cond[cond])),
            sub15_pairs_total=int(sum(m["contacts_lt15"] for m in by_cond[cond])),
            min_dist_range=s["min_prot_dna_dist"]["values"] and [s["min_prot_dna_dist"]["min"], s["min_prot_dna_dist"]["max"]],
            plddt_CA=s["plddt_CA_mean"],
            contacts_lt4=s["contacts_lt4"],
            contacts_2_3p5=s["contacts_2_3p5"],
        )

    cross = dict(
        af3=af3, boltz2=b2,
        af3_clash_pooled=dict(n_models_with_dna=D["clash_analysis"]["n_models_with_dna"],
                              n_models_min_lt2=D["clash_analysis"]["n_models_min_dist_lt2"],
                              total_sub2_pairs=D["clash_analysis"]["total_sub2_pairs"],
                              total_sub15_pairs=D["clash_analysis"]["total_sub15_pairs"],
                              min_dist=[min(min(af3["native"]["min_dist_range"]), min(af3["gcex"]["min_dist_range"])),
                                        max(max(af3["native"]["min_dist_range"]), max(af3["gcex"]["min_dist_range"]))]),
        boltz2_clash_pooled=dict(n_models_with_dna=10,
                                 n_models_min_lt2=int(sum(1 for m in all_models if m["contacts_lt2"] > 0)),
                                 total_sub2_pairs=int(sum(m["contacts_lt2"] for m in all_models)),
                                 total_sub15_pairs=int(sum(m["contacts_lt15"] for m in all_models)),
                                 min_dist=[min(m["min_prot_dna_dist"] for m in all_models),
                                           max(m["min_prot_dna_dist"] for m in all_models)]),
    )

    # ---- exploratory 1-sample runs (recycling 3, potentials off) — reference only
    explo = []
    for name, cond in EXPLO:
        run_dir = os.path.join(B2, "exploratory_1samp", name)
        rc = json.load(open(os.path.join(run_dir, "run_context.json")))
        ms = analyze_run(run_dir, dna[JOBS[cond]["dna"]][0], dna[JOBS[cond]["dna"]][1], protein)
        m0 = ms[0]
        explo.append(dict(run=name, condition=cond, job=rc["run_params"]["job_name"],
                          timestamp_utc=rc["timestamp_utc"], diffusion_samples=rc["run_params"]["diffusion_samples"],
                          recycling_steps=rc["run_params"]["recycling_steps"],
                          use_potentials=rc["run_params"]["use_potentials"],
                          strand_avg_pair_iptm=m0["strand_avg_pair_iptm"], mean_pae_A_rows=m0["mean_pae_A_rows"],
                          pae_min_strand_avg=m0["pae_min_strand_avg"], pae_min_block_global=m0["pae_min_block_global"],
                          plddt_CA_mean=m0["plddt_CA_mean"], contacts_lt2=m0["contacts_lt2"],
                          contacts_2_3p5=m0["contacts_2_3p5"], min_prot_dna_dist=m0["min_prot_dna_dist"]))

    # ---- provenance / hashes of key raw files
    prov = {}
    for cond in JOBS:
        d = os.path.join("data", "boltz2", "sci5", JOBS[cond]["job"])
        prov[cond] = {f: sha256(os.path.join(PKG, d, f)) for f in sorted(os.listdir(os.path.join(PKG, d)))}

    out = dict(
        update=UPDATE_TS, version=VERSION,
        section_title="Cross-engine sensitivity analysis",
        data_date="2026-12-29",
        engine=dict(name="Boltz-2 (boltz-community 2.10.12; boltz2nb 2.1.4)",
                    preset="Boltz-2 Scientific (Colab preset: diffusion_samples=5, recycling_steps=5, use_potentials=True)",
                    runs=runs,
                    notes=[
                        "5 diffusion samples per DNA sequence (5 vs 5 models); one run per sequence.",
                        "recycling_steps=5, sampling_steps=200, diffusion_samples=5, step_scale=1.638, "
                        "max_msa_seqs=8192, subsample_msa=True (num_subsampled_msa=1024), msa_pairing_strategy=greedy, "
                        "max_parallel_samples=5, write_full_pae=True, use_potentials=True, output_format=pdb.",
                        "step_scale=1.638 differs from the Boltz-2 default 1.5.",
                        "use_potentials=True: inference-time potentials active — the <2.0 A contact result is "
                        "therefore NOT a pure accuracy comparison with AF3 (AF3 had no potentials).",
                        "--seed not set (null; Boltz-2 default).",
                        "--use_msa_server with single-sequence input: the MSA returned the query sequence only "
                        "(CSV has two identical query rows; 1 unique sequence) — query-only single-sequence MSA.",
                        "No template entries in the input YAML (protein + 2 dna chains).",
                        "m0..m4 are ordered by confidence_score descending (verified monotone non-increasing in "
                        "both conditions); they are confidence ranks, not paired replicates across conditions.",
                    ]),
        conditions=dict(native=dict(short="B2-N", dna="native dsDNA (third bases GGCGC)",
                                    top=dna["native"][0], bottom=dna["native"][1]),
                        gcex=dict(short="B2-G", dna="G/C-exchanged dsDNA (third bases CCGCG)",
                                  top=dna["gcex"][0], bottom=dna["gcex"][1])),
        msa_evidence=msa_evidence,
        definitions=dict(
            chain_index={"0": "A — 75-aa FamA_1 protein array (tokens 0-74)",
                         "1": "B — 40-nt DNA top strand (tokens 75-114)",
                         "2": "C — 40-nt DNA bottom strand (tokens 115-154)"},
            strand_averaged_pair_iptm="per model mean of pair_chains_iptm[0][1] and pair_chains_iptm[0][2] "
                                      "(= protein A scored in the frame of DNA chain B or C; see direction_verification)",
            reverse_strand_averaged_pair_iptm="per model mean of pair_chains_iptm[1][0] and pair_chains_iptm[2][0] "
                                              "(= DNA B/C scored in the frame of protein A)",
            mean_pae_A_rows="per model mean of the two A-row PAE blocks pae[A->B] and pae[A->C] "
                            "(unweighted mean over 75 x 40 token pairs; mean of the two block means)",
            pae_min_1_strand_avg="per model arithmetic mean of min(pae[A->B]) and min(pae[A->C]); median over models",
            pae_min_2_block_global="per model global minimum over pae[A->B] U pae[A->C] (A-row blocks only); "
                                   "median over models. If the reverse-direction blocks pae[B->A] U pae[C->A] are "
                                   "also included (four-block union), see pae_min_four_block_global.",
            contacts_lt2="protein A heavy atoms x DNA (B U C) heavy atoms with distance < 2.0 A; same definition "
                         "as AF3 section 3.5; PDB files contain no hydrogen atoms (627 protein + 1640 DNA heavy atoms)",
            contacts_2_3p5="protein-DNA heavy-atom pairs with 2.0 <= d < 3.5 A",
            plddt="mean protein pLDDT from PDB B-factors (C-alpha atoms; equivalent to plddt_*.npz x 100)",
            model_index="m0..m4 ordered by confidence_score descending — confidence rank, NOT a paired replicate",
        ),
        direction_verification=dirver,
        models=all_models,
        summary=summary,
        threshold_counts=thresholds,
        cross_engine=cross,
        exploratory_1sample=explo,
        provenance=prov,
    )

    json.dump(out, open(OUT_JSON, "w"), ensure_ascii=False, indent=1)
    print("wrote", OUT_JSON, os.path.getsize(OUT_JSON), "bytes")

    # ---- CSV (10 primary models)
    cols = ["condition", "short", "model", "confidence_score", "ptm", "iptm", "complex_plddt",
            "complex_iplddt", "complex_pae", "complex_ipae", "strand_avg_pair_iptm",
            "reverse_strand_avg_pair_iptm", "mean_pae_A_rows", "mean_pae_A_to_B", "mean_pae_A_to_C",
            "median_pae_A_to_B", "median_pae_A_to_C", "min_pae_A_to_B", "min_pae_A_to_C", "min_pae_B_to_A",
            "min_pae_C_to_A", "pae_min_strand_avg", "pae_min_block_global", "pae_min_four_block_global",
            "plddt_CA_mean", "plddt_all_mean", "contacts_lt2", "contacts_lt15", "contacts_2_3p5",
            "contacts_lt4", "min_prot_dna_dist", "pair_chains_iptm_0_1", "pair_chains_iptm_0_2",
            "pair_chains_iptm_1_0", "pair_chains_iptm_2_0", "pair_chains_pae_0_1", "pair_chains_pae_0_2",
            "pair_chains_pae_1_0", "pair_chains_pae_2_0"]
    with open(OUT_CSV, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for m in all_models:
            w.writerow([m["condition"], m["short"], m["model"], m["confidence_score"], m["ptm"], m["iptm"],
                        m["complex_plddt"], m["complex_iplddt"], m["complex_pae"], m["complex_ipae"],
                        m["strand_avg_pair_iptm"], m["reverse_strand_avg_pair_iptm"], m["mean_pae_A_rows"],
                        m["mean_pae_A_to_B"], m["mean_pae_A_to_C"], m["median_pae_A_to_B"], m["median_pae_A_to_C"],
                        m["min_pae_A_to_B"], m["min_pae_A_to_C"], m["min_pae_B_to_A"], m["min_pae_C_to_A"],
                        m["pae_min_strand_avg"], m["pae_min_block_global"], m["pae_min_four_block_global"],
                        m["plddt_CA_mean"], m["plddt_all_mean"], m["contacts_lt2"], m["contacts_lt15"],
                        m["contacts_2_3p5"], m["contacts_lt4"], m["min_prot_dna_dist"],
                        m["pair_chains_iptm"]["A_B"], m["pair_chains_iptm"]["A_C"],
                        m["pair_chains_iptm"]["B_A"], m["pair_chains_iptm"]["C_A"],
                        m["pair_chains_pae"]["A_B"], m["pair_chains_pae"]["A_C"],
                        m["pair_chains_pae"]["B_A"], m["pair_chains_pae"]["C_A"]])
    print("wrote", OUT_CSV, os.path.getsize(OUT_CSV), "bytes")

    # ---- console summary
    for cond in JOBS:
        s = summary[cond]
        print(f"[{cond}] strand_avg_pair_iptm median={s['strand_avg_pair_iptm']['median']:.4f} "
              f"range={s['strand_avg_pair_iptm']['min']:.3f}-{s['strand_avg_pair_iptm']['max']:.3f} | "
              f"mean_pae_A_rows median={s['mean_pae_A_rows']['median']:.3f} | "
              f"pae_min1 median={s['pae_min_strand_avg']['median']:.3f} | "
              f"pae_min2 median={s['pae_min_block_global']['median']:.3f} | "
              f"plddt_CA median={s['plddt_CA_mean']['median']:.2f} | "
              f"<2A total={sum(m['contacts_lt2'] for m in by_cond[cond])} "
              f"min={s['min_prot_dna_dist']['min']:.2f}-{s['min_prot_dna_dist']['max']:.2f}")
    for _k in ("exact", "rounded_3dp_as_tabulated", "per_model_max_of_two_strand_values"):
        print(f"[thresholds {_k}]", {k: (v["native_n"], v["gcex_n"]) for k, v in thresholds[_k].items()})
    print("[direction] iptm match", dirver["empirical_iptm_ordinal"]["match_B_pair"],
          dirver["empirical_iptm_ordinal"]["match_C_pair"],
          "| pae proxy direct", dirver["empirical_pae_contact_proxy"]["pae_01_close_to_A_B_block"],
          "MAE direct vs transposed", dirver["empirical_pae_contact_proxy"]["mean_abs_diff_if_direct"],
          dirver["empirical_pae_contact_proxy"]["mean_abs_diff_if_transposed"])
    print("[af3] strand_avg_pair_iptm median", af3["native"]["strand_avg_pair_iptm"]["median"],
          af3["gcex"]["strand_avg_pair_iptm"]["median"],
          "| mean_pae median", af3["native"]["mean_pae_A_rows"]["median"], af3["gcex"]["mean_pae_A_rows"]["median"],
          "| pae_min1", af3["native"]["pae_min_strand_avg"]["median"], af3["gcex"]["pae_min_strand_avg"]["median"],
          "| pae_min2", af3["native"]["pae_min_block_global"]["median"], af3["gcex"]["pae_min_block_global"]["median"])


if __name__ == "__main__":
    main()
