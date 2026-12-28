#!/usr/bin/env python3
# 업데이트: 2026-12-28 17:55 KST
"""01_analyze_af3_15models.py — Claude Conjecture #135 (Erebia disa Helitron 15-aa repeat code)

Recomputes every AF3 metric for the three completed AlphaFold Server v3 jobs
(3 conditions x 5 models = 15 models) directly from the local raw AF3 output, and
re-checks the Phase-1 33/33 H->G / N->C code matrix from the packaged Phase-1 snapshot.
Reads only local files; writes:

  results/verified_numbers.json          all per-model values, ranges, comparisons,
                                          delta-vs-apo branch, clash analysis, ranking-score
                                          inversion, pos4 (H/N) contact-slip map, DNA duplex
                                          base-pairing check, chain verification, Phase-1 recheck
  results/af3_15model_table.csv          one row per model
  results/pos4_contact_slip_map.csv      one row per DNA model x pos4 residue (50 rows)
  results/per_residue_plddt_min_dist.csv one row per residue (75) with condition means

Raw AF3 output (default root ../../research/conjecture-135; override with --af3-root):
  af3_native_native/      75-aa FamA_1 array + native 5' repeat dsDNA (40 bp)     seed 135001
  af3_native_GCexchanged/ 75-aa FamA_1 array + G/C-exchanged repeat dsDNA (40 bp) seed 135002
  af3_native_apo/         75-aa FamA_1 array alone (apo)                          seed 135006

Design (from the Phase-1 audit):
  protein (75 aa) = 5 x 15-aa units of E. disa FamA_1 (ORF OZ186320.1|-|2|5650704|5651738):
    U1 PQSNRKAVQQYTAAH  pos4 N
    U2 PQVHQEAVQRYTVTH  pos4 H
    U3 PQVNQEAVQRYTAAH  pos4 N
    U4 PEIHRQAAFRYQHMH  pos4 H
    U5 PQVHRECVSRYSKTH  pos4 H
  Code rule: last unit <-> first repeat; H -> G, N -> C (N with Thr at unit position 7 -> G).
  top strand DNA (5'->3', 40 nt) = 10-nt native 5' flank "GCTGCTCGTG" + 20-nt 4-bp repeat array
  ("CTGACTGACTCACTGACTCA" native; "CTCACTCACTGACTCACTGA" G/C-exchanged) + 10-nt 3' flank
  "TTGATCACCT".  Third bases of the five 4-bp repeats sit at top-strand positions 13, 17, 21,
  25, 29 (native G,G,C,G,C; G/C-exchanged C,C,G,C,G).  Canonical alignment predicted by the
  code: residue 4 (U1) <-> repeat 5 (top 29), 19 (U2) <-> 25, 34 (U3) <-> 21, 49 (U4) <-> 17,
  64 (U5) <-> 13.

Chain identity is asserted from each output mmCIF (label_asym_id, CA/P sequences) and from
full-data token counts — NOT assumed from the input order.  In all three jobs the output chain
order matches the submitted order: A = protein (75 aa), B = DNA top strand (40 nt),
C = DNA bottom strand (40 nt) for the two dsDNA jobs.
"""
import argparse
import csv
import hashlib
import json
import os
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RESULTS = os.path.join(PKG, "results")
os.makedirs(RESULTS, exist_ok=True)

UPDATE_TS = os.environ.get("CONJ135_UPDATE_TS", "2026-12-28 17:55 KST")

INPUT_JSON = {
    "native": "af3_135_native_array_native_dsDNA.json",
    "gcex": "af3_135_native_array_GCexchanged_dsDNA.json",
    "apo": "af3_135_native_array_apo.json",
}
_j = lambda k: json.load(open(os.path.join(PKG, "inputs", INPUT_JSON[k])))[0]
PROTEIN = [s for s in _j("native")["sequences"] if "proteinChain" in s][0]["proteinChain"]["sequence"]
assert len(PROTEIN) == 75
assert all([s for s in _j(k)["sequences"] if "proteinChain" in s][0]["proteinChain"]["sequence"] == PROTEIN
           for k in INPUT_JSON)

DNA = {}
for _k in ("native", "gcex"):
    _d = [s for s in _j(_k)["sequences"] if "dnaSequence" in s]
    assert len(_d) == 2
    DNA[_k] = dict(top=_d[0]["dnaSequence"]["sequence"], bottom=_d[1]["dnaSequence"]["sequence"])
    assert len(DNA[_k]["top"]) == 40 and len(DNA[_k]["bottom"]) == 40
    _rc = DNA[_k]["top"].translate(str.maketrans("ACGT", "TGCA"))[::-1]
    assert DNA[_k]["bottom"] == _rc
assert DNA["native"]["top"] == "GCTGCTCGTGCTGACTGACTCACTGACTCATTGATCACCT"
assert DNA["gcex"]["top"] == "GCTGCTCGTGCTCACTCACTGACTCACTGATTGATCACCT"
assert DNA["native"]["top"][:10] == "GCTGCTCGTG" and DNA["native"]["top"][30:] == "TTGATCACCT"
assert DNA["native"]["top"][10:30] == "CTGACTGACTCACTGACTCA"
assert DNA["gcex"]["top"][10:30] == "CTCACTCACTGACTCACTGA"

# ------------------------------------------------------------------ unit / code definitions
UNITS = [PROTEIN[i * 15:(i + 1) * 15] for i in range(5)]
POS4_RESIDUES = [4, 19, 34, 49, 64]
UNIT_START = [1 + 15 * i for i in range(5)]


def code_base(unit):
    """Phase-1 rule (last unit aligned to first repeat): H -> G; N -> C; N with Thr at unit position 7 -> G."""
    v = unit[3]
    t7 = unit[6]
    if v == "H" or (v == "N" and t7 == "T"):
        return "G"
    if v == "N":
        return "C"
    return "?"


CODE_EXPECTED = [code_base(u) for u in UNITS]          # U1..U5 (N->C order) = C G C G G
assert "".join(CODE_EXPECTED) == "CGCGG"
# canonical alignment: last unit (U5) <-> first repeat (R1, top pos 13) ... U1 <-> R5 (top pos 29)
CANONICAL_TOP_POS = {4: 29, 19: 25, 34: 21, 49: 17, 64: 13}
CANONICAL_REPEAT_INDEX = {64: 1, 49: 2, 34: 3, 19: 4, 4: 5}
THIRD_BASE_TOP_POS = [13, 17, 21, 25, 29]
REPEAT_TOP_RANGE = (11, 30)
CODE_EXPECTED_BY_RES = {POS4_RESIDUES[i]: CODE_EXPECTED[i] for i in range(5)}

# ------------------------------------------------------------------ chain-type maps
AA3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G",
       "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
       "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
NT1 = {"DA": "A", "DC": "C", "DG": "G", "DT": "T"}
BASE_ATOMS = {"N1", "N2", "N3", "N4", "N6", "N7", "N9", "C2", "C4", "C5", "C6", "O2", "O4", "O6", "C8", "C7", "C5M"}
BACKBONE_ATOMS = {"N", "CA", "C", "O"}
# Watson-Crick H-bond atom pairs (top base -> bottom base)
WC_PAIRS = {"A": {"T": [("N1", "N3"), ("N6", "O4")]},
            "T": {"A": [("N3", "N1"), ("O4", "N6")]},
            "G": {"C": [("N1", "N3"), ("N2", "O2"), ("O6", "N4")]},
            "C": {"G": [("N3", "N1"), ("O2", "N2"), ("N4", "O6")]}}

CONDITIONS = {
    "native": dict(
        short="N", dir="af3_native_native", stem="fold_conj135_native_array_native_dsdna",
        seed="135001", job="CONJ135_native_array_native_dsDNA",
        input_json=INPUT_JSON["native"], has_dna=True, dna_top=DNA["native"]["top"],
        dna_bottom=DNA["native"]["bottom"], expected_tokens={"A": 75, "B": 40, "C": 40},
        expected_atoms_A=628,
        label="FamA_1 75-aa array + native 5' repeat dsDNA (40 bp)",
        dna_name="native dsDNA (40 bp)"),
    "gcex": dict(
        short="G", dir="af3_native_GCexchanged", stem="fold_conj135_native_array_gcexchanged_dsdna",
        seed="135002", job="CONJ135_native_array_GCexchanged_dsDNA",
        input_json=INPUT_JSON["gcex"], has_dna=True, dna_top=DNA["gcex"]["top"],
        dna_bottom=DNA["gcex"]["bottom"], expected_tokens={"A": 75, "B": 40, "C": 40},
        expected_atoms_A=628,
        label="FamA_1 75-aa array + G/C-exchanged repeat dsDNA (40 bp)",
        dna_name="G/C-exchanged dsDNA (40 bp)"),
    "apo": dict(
        short="A", dir="af3_native_apo", stem="fold_conj135_native_array_apo",
        seed="135006", job="CONJ135_native_array_apo",
        input_json=INPUT_JSON["apo"], has_dna=False, dna_top=None, dna_bottom=None,
        expected_tokens={"A": 75}, expected_atoms_A=628,
        label="FamA_1 75-aa array alone (apo)",
        dna_name=None),
}
ORDER = ["native", "gcex", "apo"]
DNA_CONDS = ["native", "gcex"]


def load_cif(path):
    """Parse the _atom_site loop of an AF3 mmCIF (quoted atom names cleaned)."""
    lines = open(path).read().splitlines()
    i0 = lines.index("_atom_site.group_PDB")
    cols = []
    j = i0
    while lines[j].startswith("_atom_site."):
        cols.append(lines[j].strip())
        j += 1
    atoms = []
    for l in lines[j:]:
        if l.startswith("#"):
            break
        f = l.split()
        if len(f) < len(cols):
            continue
        d = dict(zip(cols, f))
        g = lambda k: d[k].strip('"')
        atoms.append(dict(
            rec=d["_atom_site.group_PDB"], el=d["_atom_site.type_symbol"],
            atom=g("_atom_site.label_atom_id"), comp=g("_atom_site.label_comp_id"),
            chain=d["_atom_site.label_asym_id"],
            res=(int(d["_atom_site.label_seq_id"]) if d["_atom_site.label_seq_id"] != "." else 0),
            x=float(d["_atom_site.Cartn_x"]), y=float(d["_atom_site.Cartn_y"]),
            z=float(d["_atom_site.Cartn_z"]),
            plddt=float(d["_atom_site.B_iso_or_equiv"])))
    return atoms


def coords(atomlist):
    return np.array([[a["x"], a["y"], a["z"]] for a in atomlist], dtype=float)


def dmat(X, Y):
    if len(X) == 0 or len(Y) == 0:
        return np.zeros((len(X), len(Y)))
    return np.sqrt(((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1))


def seq_from_atoms(atoms, chain):
    seen = {}
    for a in atoms:
        if a["chain"] != chain or a["res"] in seen:
            continue
        if a["atom"] == "CA":
            seen[a["res"]] = AA3[a["comp"]]
        elif a["atom"] == "P":
            seen[a["res"]] = NT1[a["comp"]]
    return "".join(seen[k] for k in sorted(seen))


def top_pos_of(chain, res):
    """Top-strand coordinate (1..40) of a DNA nucleotide (chain B = top, C = bottom)."""
    return res if chain == "B" else 41 - res


def top_base(top, pos):
    return top[pos - 1]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_inputs(af3_root):
    """Check the 3 packaged input JSONs against the submitted job_request.json and the rules."""
    checks = {}
    for cond in ORDER:
        c = CONDITIONS[cond]
        d = os.path.join(af3_root, c["dir"])
        jr_path = os.path.join(d, c["stem"] + "_job_request.json")
        raw = json.load(open(jr_path))
        jr = (raw if isinstance(raw, list) else [raw])[0]
        packaged = json.load(open(os.path.join(PKG, "inputs", c["input_json"])))
        pj = (packaged if isinstance(packaged, list) else [packaged])[0]
        prot = [s for s in jr["sequences"] if "proteinChain" in s][0]["proteinChain"]
        nuc = [s for s in jr["sequences"] if "dnaSequence" in s]
        tdir = os.path.join(d, "templates")
        entry = dict(
            condition=cond, job_name=jr["name"], seed=str(jr["modelSeeds"][0]),
            seed_expected=c["seed"], name_expected=c["job"],
            input_file=c["input_json"], input_sha256=sha256(os.path.join(PKG, "inputs", c["input_json"])),
            packaged_input_identical=(packaged == raw),
            protein_len=len(prot["sequence"]), protein_equals_array=(prot["sequence"] == PROTEIN),
            useStructureTemplate=prot.get("useStructureTemplate"),
            n_proteinChain=sum(1 for s in jr["sequences"] if "proteinChain" in s),
            n_dnaSequence=len(nuc),
            template_dir_present=os.path.isdir(tdir),
            dialect=jr.get("dialect"), version=jr.get("version"),
            n_sequences=len(jr["sequences"]))
        if c["has_dna"]:
            entry["dna_seqs_match"] = (nuc[0]["dnaSequence"]["sequence"] == c["dna_top"]
                                       and nuc[1]["dnaSequence"]["sequence"] == c["dna_bottom"])
            entry["dna_top_len"] = len(nuc[0]["dnaSequence"]["sequence"])
            entry["dna_bottom_len"] = len(nuc[1]["dnaSequence"]["sequence"])
        else:
            entry["dna_seqs_match"] = True
            entry["dna_top_len"] = 0
            entry["dna_bottom_len"] = 0
        checks[cond] = entry
        assert entry["job_name"] == c["job"] and entry["seed"] == c["seed"], entry
        assert entry["packaged_input_identical"], ("packaged input differs from job_request", cond)
        assert entry["protein_equals_array"] and entry["useStructureTemplate"] is False, entry
        assert entry["template_dir_present"] is False, ("templates dir present", cond)
        assert entry["dialect"] == "alphafoldserver" and entry["version"] == 3, entry
        assert entry["n_dnaSequence"] == (2 if c["has_dna"] else 0)
        assert entry["dna_seqs_match"]
    return checks


def pos4_readout(atoms, top):
    """Per pos4 residue: nearest sidechain base and canonical 3rd-base contact assessment."""
    out = []
    a_atoms = [a for a in atoms if a["chain"] == "A"]
    dna = [a for a in atoms if a["chain"] in ("B", "C")]
    nt_groups = {}
    for a in dna:
        nt_groups.setdefault((a["chain"], a["res"]), []).append(a)
    for i, pr in enumerate(POS4_RESIDUES):
        pa = [a for a in a_atoms if a["res"] == pr]
        pasc = [a for a in pa if a["atom"] not in BACKBONE_ATOMS]
        aa = AA3[pa[0]["comp"]]
        contacts = []
        nearest_sc = (99.0, None)
        nearest_any = (99.0, None)
        for (ch, nt), na in sorted(nt_groups.items()):
            dm_all = float(min(np.linalg.norm([x["x"] - y["x"], x["y"] - y["y"], x["z"] - y["z"]])
                               for x in pa for y in na))
            base_na = [y for y in na if y["atom"] in BASE_ATOMS]
            dm_sc = float(min(np.linalg.norm([x["x"] - y["x"], x["y"] - y["y"], x["z"] - y["z"]])
                              for x in pasc for y in base_na)) if base_na else 99.0
            tp = top_pos_of(ch, nt)
            base_contacted = NT1[na[0]["comp"]]
            rec = dict(chain=ch, dna_res=int(nt), top_pos=int(tp), contacted_base=base_contacted,
                       top_base=top_base(top, tp), dist=round(dm_all, 2))
            if dm_all < 4.0:
                contacts.append(rec)
            if dm_sc < nearest_sc[0]:
                nearest_sc = (dm_sc, rec)
            if dm_all < nearest_any[0]:
                nearest_any = (dm_all, rec)
        contacts.sort(key=lambda x: x["dist"])
        cp = CANONICAL_TOP_POS[pr]
        canon_contacts = [x for x in contacts if x["top_pos"] == cp]
        exp = CODE_EXPECTED_BY_RES[pr]
        out.append(dict(
            res=pr, aa=aa, unit_index=i + 1, code_expected=exp,
            canonical_repeat_index=CANONICAL_REPEAT_INDEX[pr], canonical_top_pos=cp,
            canonical_top_base=top_base(top, cp),
            nearest_sidechain_base=dict(
                chain=nearest_sc[1]["chain"], dna_res=nearest_sc[1]["dna_res"],
                top_pos=nearest_sc[1]["top_pos"], contacted_base=nearest_sc[1]["contacted_base"],
                top_base=nearest_sc[1]["top_base"], dist=round(nearest_sc[0], 2),
                within_4A=bool(nearest_sc[0] < 4.0)) if nearest_sc[1] else None,
            nearest_any_atom=dict(
                chain=nearest_any[1]["chain"], dna_res=nearest_any[1]["dna_res"],
                top_pos=nearest_any[1]["top_pos"], contacted_base=nearest_any[1]["contacted_base"],
                top_base=nearest_any[1]["top_base"], dist=round(nearest_any[0], 2)),
            contacts_lt4=contacts,
            contact_top_positions_lt4=sorted(set(x["top_pos"] for x in contacts)),
            canonical_contact=bool(canon_contacts),
            canonical_contact_detail=canon_contacts,
            code_match_top_strand=bool(canon_contacts and top_base(top, cp) == exp),
            code_match_contacted_base=bool(canon_contacts and any(x["contacted_base"] == exp for x in canon_contacts)),
        ))
    return out


def base_pairing(atoms, chain_b, chain_c):
    """Watson-Crick duplex check of the 40-bp DNA in the model (B = top, C = bottom)."""
    bmap, cmap = {}, {}
    for a in atoms:
        if a["chain"] == "B":
            bmap.setdefault(a["res"], []).append(a)
        elif a["chain"] == "C":
            cmap.setdefault(a["res"], []).append(a)
    n = 40
    paired_minbase = 0
    paired_wc = 0
    min_dists = []
    wc_dists = []
    for p in range(1, n + 1):
        q = 41 - p
        ba, ca = bmap[p], cmap[q]
        bb = NT1[ba[0]["comp"]]
        cb = NT1[ca[0]["comp"]]
        dmin = float(min(np.linalg.norm([x["x"] - y["x"], x["y"] - y["y"], x["z"] - y["z"]])
                         for x in ba for y in ca))
        min_dists.append(dmin)
        if dmin < 4.0:
            paired_minbase += 1
        bd = {x["atom"]: x for x in ba}
        cd = {y["atom"]: y for y in ca}
        ok = False
        if cb in WC_PAIRS.get(bb, {}):
            for xa, ya in WC_PAIRS[bb][cb]:
                if xa in bd and ya in cd:
                    d = float(np.linalg.norm([bd[xa]["x"] - cd[ya]["x"], bd[xa]["y"] - cd[ya]["y"],
                                              bd[xa]["z"] - cd[ya]["z"]]))
                    wc_dists.append(d)
                    if d < 4.0:
                        ok = True
        if ok:
            paired_wc += 1
    return dict(n_bp=40, n_paired_min_base_lt4A=int(paired_minbase),
                n_paired_wc_hbond_lt4A=int(paired_wc),
                mean_min_base_dist=round(float(np.mean(min_dists)), 2),
                max_min_base_dist=round(float(np.max(min_dists)), 2),
                n_wc_hbond_atom_pairs_lt4A=int(sum(1 for d in wc_dists if d < 4.0)))


def analyze_model(af3_root, cond, m):
    c = CONDITIONS[cond]
    d = os.path.join(af3_root, c["dir"])
    stem = c["stem"]
    s = json.load(open(os.path.join(d, f"{stem}_summary_confidences_{m}.json")))
    fd = json.load(open(os.path.join(d, f"{stem}_full_data_{m}.json")))
    cif_path = os.path.join(d, f"{stem}_model_{m}.cif")
    atoms = load_cif(cif_path)

    # ------------------------------------------------------------------ chain verification
    by_chain = {}
    for a in atoms:
        by_chain.setdefault(a["chain"], []).append(a)
    out_chain_ids = sorted(by_chain.keys())
    seqs = {}
    for ch in out_chain_ids:
        seqs[ch] = seq_from_atoms(atoms, ch)
    heavy = {ch: len(al) for ch, al in by_chain.items()}
    assert seqs["A"] == PROTEIN, (cond, m, "chain A sequence mismatch")
    if c["has_dna"]:
        assert seqs["B"] == c["dna_top"], (cond, m, "chain B DNA top mismatch")
        assert seqs["C"] == c["dna_bottom"], (cond, m, "chain C DNA bottom mismatch")
        assert out_chain_ids == ["A", "B", "C"], (cond, m, out_chain_ids)
    else:
        assert out_chain_ids == ["A"], (cond, m, out_chain_ids)

    chain_to_role = {"A": "protein", "B": "dna_top", "C": "dna_bottom"}
    input_order = ["protein", "dna_top", "dna_bottom"] if c["has_dna"] else ["protein"]
    output_order_by_id = [chain_to_role[ch] for ch in out_chain_ids]
    rearranged = output_order_by_id != input_order

    tokch = np.array(fd["token_chain_ids"])
    atomch = np.array(fd["atom_chain_ids"])
    token_counts = {ch: int((tokch == ch).sum()) for ch in out_chain_ids}
    atom_counts_fd = {ch: int((atomch == ch).sum()) for ch in out_chain_ids}
    assert token_counts == c["expected_tokens"], (cond, m, token_counts, c["expected_tokens"])
    assert atom_counts_fd == heavy, (cond, m, atom_counts_fd, heavy)
    assert atom_counts_fd["A"] == c["expected_atoms_A"], (cond, m, atom_counts_fd["A"])
    assert list(s["chain_ids"]) == out_chain_ids, (cond, m, s["chain_ids"], out_chain_ids)

    # ------------------------------------------------------------------ summary confidence
    cidx = {ch: i for i, ch in enumerate(out_chain_ids)}
    cpi = s["chain_pair_iptm"]
    cpm = s["chain_pair_pae_min"]

    def pair_iptm(ch1, ch2):
        v = cpi[cidx[ch1]][cidx[ch2]]
        return None if v is None else float(v)

    def pair_pae_sum(ch1, ch2):
        v = cpm[cidx[ch1]][cidx[ch2]]
        return None if v is None else float(v)

    chain_iptm = {ch: (None if s["chain_iptm"][cidx[ch]] is None else float(s["chain_iptm"][cidx[ch]]))
                  for ch in out_chain_ids}
    chain_ptm = {ch: (None if s["chain_ptm"][cidx[ch]] is None else float(s["chain_ptm"][cidx[ch]]))
                 for ch in out_chain_ids}
    iptm = None if s.get("iptm") is None else float(s["iptm"])

    # PAE matrix minima / medians (from full_data; rows = token i, columns = token j)
    pae = np.array(fd["pae"], dtype=float)
    tok_idx = {ch: np.where(tokch == ch)[0] for ch in out_chain_ids}
    A_tok = tok_idx["A"]
    pae_AA = pae[np.ix_(A_tok, A_tok)]
    pae_median_AA = round(float(np.median(pae_AA)), 2)
    pae_min_AA = round(float(pae_AA.min()), 2)

    if c["has_dna"]:
        B_tok, C_tok = tok_idx["B"], tok_idx["C"]
        pae_min_A_to_B = round(float(pae[np.ix_(A_tok, B_tok)].min()), 2)
        pae_median_A_to_B = round(float(np.median(pae[np.ix_(A_tok, B_tok)])), 2)
        pae_min_B_to_A = round(float(pae[np.ix_(B_tok, A_tok)].min()), 2)
        pae_median_B_to_A = round(float(np.median(pae[np.ix_(B_tok, A_tok)])), 2)
        pae_min_A_to_C = round(float(pae[np.ix_(A_tok, C_tok)].min()), 2)
        pae_median_A_to_C = round(float(np.median(pae[np.ix_(A_tok, C_tok)])), 2)
        pae_min_C_to_A = round(float(pae[np.ix_(C_tok, A_tok)].min()), 2)
        pae_median_C_to_A = round(float(np.median(pae[np.ix_(C_tok, A_tok)])), 2)
        pae_min_B_to_C = round(float(pae[np.ix_(B_tok, C_tok)].min()), 2)
        pae_median_B_to_C = round(float(np.median(pae[np.ix_(B_tok, C_tok)])), 2)
        pae_min_C_to_B = round(float(pae[np.ix_(C_tok, B_tok)].min()), 2)
        pae_median_C_to_B = round(float(np.median(pae[np.ix_(C_tok, B_tok)])), 2)
        crosscheck_A_to_B = round(float(pair_pae_sum("A", "B")), 2)
        crosscheck_A_to_C = round(float(pair_pae_sum("A", "C")), 2)
        assert abs(crosscheck_A_to_B - pae_min_A_to_B) <= 0.15, (cond, m, crosscheck_A_to_B, pae_min_A_to_B)
        assert abs(crosscheck_A_to_C - pae_min_A_to_C) <= 0.15, (cond, m, crosscheck_A_to_C, pae_min_A_to_C)
        crosscheck_B_to_C = round(float(pair_pae_sum("B", "C")), 2)
        assert abs(crosscheck_B_to_C - pae_min_B_to_C) <= 0.15, (cond, m, crosscheck_B_to_C, pae_min_B_to_C)
    else:
        pae_min_A_to_B = pae_median_A_to_B = pae_min_B_to_A = pae_median_B_to_A = None
        pae_min_A_to_C = pae_median_A_to_C = pae_min_C_to_A = pae_median_C_to_A = None
        pae_min_B_to_C = pae_median_B_to_C = pae_min_C_to_B = pae_median_C_to_B = None
        crosscheck_A_to_B = crosscheck_A_to_C = crosscheck_B_to_C = None

    # ------------------------------------------------------------------ atoms by role
    A = by_chain["A"]
    Bc = by_chain.get("B", [])
    Cc = by_chain.get("C", [])
    Dn = Bc + Cc
    XA = coords(A)
    XD = coords(Dn) if Dn else np.zeros((0, 3))

    # ---- pLDDT
    plddt_protein_all = round(float(np.mean([a["plddt"] for a in A])), 2)
    plddt_protein_CA = round(float(np.mean([a["plddt"] for a in A if a["atom"] == "CA"])), 2)
    plddt_per_unit = [round(float(np.mean([a["plddt"] for a in A if UNIT_START[i] <= a["res"] <= UNIT_START[i] + 14])), 2)
                      for i in range(5)]
    plddt_pos4_residues = {str(r): round(float(np.mean([a["plddt"] for a in A if a["res"] == r])), 2)
                           for r in POS4_RESIDUES}
    if c["has_dna"]:
        plddt_dna_B = round(float(np.mean([a["plddt"] for a in Bc])), 2)
        plddt_dna_C = round(float(np.mean([a["plddt"] for a in Cc])), 2)
        plddt_dna_all = round(float(np.mean([a["plddt"] for a in Dn])), 2)
        plddt_dna_P = round(float(np.mean([a["plddt"] for a in Dn if a["atom"] == "P"])), 2)
    else:
        plddt_dna_B = plddt_dna_C = plddt_dna_all = plddt_dna_P = None

    # ---- protein-DNA contacts (all heavy atoms)
    if Dn:
        D = dmat(XA, XD)
        contacts_lt4 = int((D < 4.0).sum())
        contacts_lt2 = int((D < 2.0).sum())
        contacts_lt15 = int((D < 1.5).sum())
        min_idx = np.unravel_index(int(D.argmin()), D.shape)
        min_dist = round(float(D[min_idx]), 2)
        pa = A[min_idx[0]]
        da = Dn[min_idx[1]]
        min_pair = dict(protein_res=int(pa["res"]), protein_aa=pa["comp"], protein_atom=pa["atom"],
                        dna_chain=da["chain"], dna_res=int(da["res"]), dna_comp=da["comp"],
                        dna_atom=da["atom"], top_pos=int(top_pos_of(da["chain"], da["res"])),
                        dist=min_dist)
        sub2 = []
        for i, j in np.argwhere(D < 2.0):
            p2 = A[i]
            d2 = Dn[j]
            sub2.append(dict(protein_res=int(p2["res"]), protein_aa=p2["comp"], protein_atom=p2["atom"],
                             dna_chain=d2["chain"], dna_res=int(d2["res"]), dna_comp=d2["comp"],
                             dna_atom=d2["atom"], top_pos=int(top_pos_of(d2["chain"], d2["res"])),
                             dist=round(float(D[i, j]), 2)))
        sub2.sort(key=lambda x: x["dist"])
        contact_res = sorted(set(int(A[i]["res"]) for i, j in np.argwhere(D < 4.0)))
        contact_nts = sorted(set((Dn[j]["chain"], int(Dn[j]["res"])) for i, j in np.argwhere(D < 4.0)))
        contact_top_pos = sorted(set(int(top_pos_of(ch, nt)) for ch, nt in contact_nts))
        contact_pair_res_nt = set((int(A[i]["res"]), Dn[j]["chain"], int(Dn[j]["res"]))
                                  for i, j in np.argwhere(D < 4.0))
        per_top_contacts = {}
        per_top_min = {}
        for tp in range(1, 41):
            jj = [j for j, a in enumerate(Dn) if top_pos_of(a["chain"], a["res"]) == tp]
            per_top_contacts[str(tp)] = int((D[:, jj] < 4.0).sum()) if jj else 0
            per_top_min[str(tp)] = round(float(D[:, jj].min()), 2) if jj else None
        n_repeat_top = len([p for p in contact_top_pos if REPEAT_TOP_RANGE[0] <= p <= REPEAT_TOP_RANGE[1]])
        n_flank_top = len(contact_top_pos) - n_repeat_top
        n_pair_repeat = sum(1 for (r, ch, nt) in contact_pair_res_nt
                            if REPEAT_TOP_RANGE[0] <= top_pos_of(ch, nt) <= REPEAT_TOP_RANGE[1])
        n_pair_flank = len(contact_pair_res_nt) - n_pair_repeat
        bp = base_pairing(atoms, Bc, Cc)
        readout = pos4_readout(atoms, c["dna_top"])
        near_pos = [r["nearest_sidechain_base"]["top_pos"] for r in readout]
        slope = float(np.polyfit(np.arange(1, 6), np.array(near_pos, dtype=float), 1)[0])
        polarity = "antiparallel_to_top_strand" if slope < 0 else "parallel_to_top_strand"
        offsets = [near_pos[i] - CANONICAL_TOP_POS[POS4_RESIDUES[i]] for i in range(5)]
        n_canon_hits = int(sum(1 for r in readout if r["canonical_contact"]))
        n_code_top = int(sum(1 for r in readout if r["code_match_top_strand"]))
        n_code_contacted = int(sum(1 for r in readout if r["code_match_contacted_base"]))
        n_near_canon = int(sum(1 for i in range(5) if near_pos[i] == CANONICAL_TOP_POS[POS4_RESIDUES[i]]))
    else:
        D = None
        contacts_lt4 = contacts_lt2 = contacts_lt15 = None
        min_dist = None
        min_pair = None
        sub2 = []
        contact_res = []
        contact_nts = []
        contact_top_pos = []
        contact_pair_res_nt = set()
        per_top_contacts = None
        per_top_min = None
        n_repeat_top = n_flank_top = n_pair_repeat = n_pair_flank = None
        bp = None
        readout = None
        near_pos = None
        slope = polarity = None
        offsets = None
        n_canon_hits = n_code_top = n_code_contacted = n_near_canon = None

    # ---- residue profile (protein)
    prof_plddt, prof_mindist = [], []
    for r in range(1, 76):
        ia = [i for i, a in enumerate(A) if a["res"] == r]
        prof_plddt.append(round(float(np.mean([A[i]["plddt"] for i in ia])), 2))
        if D is not None:
            prof_mindist.append(round(float(D[ia].min()), 2))
        else:
            prof_mindist.append(None)

    row = dict(
        condition=cond, short=c["short"], model=m, seed=c["seed"], job_name=c["job"], label=c["label"],
        n_models_condition=5,
        iptm=iptm, ptm=float(s["ptm"]), ranking_score=float(s.get("ranking_score")),
        has_clash=float(s["has_clash"]), fraction_disordered=float(s.get("fraction_disordered", 0.0)),
        chain_ids=list(s["chain_ids"]), output_chain_order_by_id=output_order_by_id,
        input_chain_order=input_order, chain_order_rearranged=bool(rearranged),
        chain_map={ch: chain_to_role[ch] for ch in out_chain_ids},
        seqs_from_cif=seqs, token_counts=token_counts, atom_counts=atom_counts_fd,
        chain_iptm=chain_iptm, chain_ptm=chain_ptm,
        pair_iptm_A_B=(pair_iptm("A", "B") if c["has_dna"] else None),
        pair_iptm_A_C=(pair_iptm("A", "C") if c["has_dna"] else None),
        pair_iptm_B_C=(pair_iptm("B", "C") if c["has_dna"] else None),
        pair_pae_min_A_to_B=(pair_pae_sum("A", "B") if c["has_dna"] else None),
        pair_pae_min_A_to_C=(pair_pae_sum("A", "C") if c["has_dna"] else None),
        pair_pae_min_B_to_C=(pair_pae_sum("B", "C") if c["has_dna"] else None),
        pae_median_AA=pae_median_AA, pae_min_AA=pae_min_AA,
        pae_min_A_to_B=pae_min_A_to_B, pae_median_A_to_B=pae_median_A_to_B,
        pae_min_B_to_A=pae_min_B_to_A, pae_median_B_to_A=pae_median_B_to_A,
        pae_min_A_to_C=pae_min_A_to_C, pae_median_A_to_C=pae_median_A_to_C,
        pae_min_C_to_A=pae_min_C_to_A, pae_median_C_to_A=pae_median_C_to_A,
        pae_min_B_to_C=pae_min_B_to_C, pae_median_B_to_C=pae_median_B_to_C,
        pae_min_C_to_B=pae_min_C_to_B, pae_median_C_to_B=pae_median_C_to_B,
        pae_min_A_to_B_summary_crosscheck=crosscheck_A_to_B,
        pae_min_A_to_C_summary_crosscheck=crosscheck_A_to_C,
        pae_min_B_to_C_summary_crosscheck=crosscheck_B_to_C,
        plddt_protein_all=plddt_protein_all, plddt_protein_CA=plddt_protein_CA,
        plddt_per_unit=plddt_per_unit, plddt_pos4_residues=plddt_pos4_residues,
        plddt_dna_B=plddt_dna_B, plddt_dna_C=plddt_dna_C, plddt_dna_all=plddt_dna_all,
        plddt_dna_P=plddt_dna_P,
        contacts_lt4=contacts_lt4, contacts_lt2=contacts_lt2, contacts_lt15=contacts_lt15,
        min_prot_dna_dist=min_dist, min_prot_dna_pair=min_pair,
        n_contact_res=(len(contact_res) if Dn else None), contact_res=contact_res,
        contact_nts=[dict(chain=ch, res=nt, top_pos=int(top_pos_of(ch, nt))) for ch, nt in contact_nts],
        contact_top_positions=contact_top_pos,
        n_contact_top_repeat=n_repeat_top, n_contact_top_flank=n_flank_top,
        n_contact_pairs_repeat=n_pair_repeat, n_contact_pairs_flank=n_pair_flank,
        per_top_contacts=per_top_contacts, per_top_min=per_top_min,
        sub2_pairs=sub2,
        base_pairing=bp,
        pos4_readout=readout,
        pos4_nearest_top_positions=near_pos,
        pos4_register_slope=(round(slope, 3) if slope is not None else None),
        pos4_polarity=polarity,
        pos4_offsets_vs_canonical=offsets,
        n_pos4_canonical_contact=n_canon_hits,
        n_pos4_code_match_top_strand=n_code_top,
        n_pos4_code_match_contacted_base=n_code_contacted,
        n_pos4_nearest_at_canonical=n_near_canon,
    )
    return row, dict(plddt=prof_plddt, min_dist_dna=prof_mindist)


def rng(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return [round(float(min(v)), 3), round(float(max(v)), 3)]


def rnd_mean(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return round(float(np.mean(v)), 3)


SCALAR_METRICS = [
    "iptm", "ptm", "ranking_score", "pair_iptm_A_B", "pair_iptm_A_C", "pair_iptm_B_C",
    "pae_median_AA", "pae_min_AA",
    "pae_min_A_to_B", "pae_median_A_to_B", "pae_min_B_to_A", "pae_median_B_to_A",
    "pae_min_A_to_C", "pae_median_A_to_C", "pae_min_C_to_A", "pae_median_C_to_A",
    "pae_min_B_to_C", "pae_median_B_to_C",
    "plddt_protein_all", "plddt_protein_CA", "plddt_dna_B", "plddt_dna_C", "plddt_dna_all", "plddt_dna_P",
    "contacts_lt4", "contacts_lt2", "contacts_lt15", "min_prot_dna_dist", "n_contact_res",
    "n_contact_top_repeat", "n_contact_top_flank", "n_contact_pairs_repeat", "n_contact_pairs_flank",
    "n_pos4_canonical_contact", "n_pos4_code_match_top_strand", "n_pos4_code_match_contacted_base",
    "n_pos4_nearest_at_canonical", "pos4_register_slope",
]


def condition_summary(rows):
    out = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        s = {"n_models": len(rr), "ranges": {}, "means": {}}
        for k in SCALAR_METRICS:
            vals = [r.get(k) for r in rr if r.get(k) is not None]
            s["ranges"][k] = rng(vals) if vals else None
            s["means"][k] = round(float(np.mean(vals)), 3) if vals else None
        s["contact_res_union"] = sorted(set(x for r in rr for x in (r["contact_res"] or [])))
        s["contact_res_core_all5"] = (sorted(set.intersection(*[set(r["contact_res"]) for r in rr]))
                                      if rr and all(r["contact_res"] is not None for r in rr) else [])
        s["contact_top_positions_union"] = sorted(set(x for r in rr for x in (r["contact_top_positions"] or [])))
        s["sub2_model_count"] = int(sum(1 for r in rr if (r["contacts_lt2"] or 0) > 0))
        s["sub2_pair_total"] = int(sum(r["contacts_lt2"] or 0 for r in rr))
        s["sub15_pair_total"] = int(sum(r["contacts_lt15"] or 0 for r in rr))
        s["models_min_lt2"] = [r["model"] for r in rr if r["min_prot_dna_dist"] is not None and r["min_prot_dna_dist"] < 2.0]
        s["models_min_lt1_5"] = [r["model"] for r in rr if r["min_prot_dna_dist"] is not None and r["min_prot_dna_dist"] < 1.5]
        s["models_has_clash_nonzero"] = [r["model"] for r in rr if r["has_clash"] != 0.0]
        out[cond] = s
    return out


COMPARE_METRICS = [
    "iptm", "ptm", "ranking_score", "pair_iptm_A_B", "pair_iptm_A_C", "pair_iptm_B_C",
    "pae_median_AA", "pae_min_AA",
    "pae_min_A_to_B", "pae_median_A_to_B", "pae_min_B_to_A", "pae_median_B_to_A",
    "pae_min_A_to_C", "pae_median_A_to_C", "pae_min_B_to_C", "pae_median_B_to_C",
    "plddt_protein_all", "plddt_protein_CA", "plddt_dna_B", "plddt_dna_C", "plddt_dna_all",
    "contacts_lt4", "contacts_lt2", "contacts_lt15", "min_prot_dna_dist", "n_contact_res",
    "n_contact_top_repeat", "n_contact_top_flank",
    "n_pos4_canonical_contact", "n_pos4_code_match_top_strand", "n_pos4_code_match_contacted_base",
]
DIRECTION = {
    "iptm": 1, "ptm": 1, "ranking_score": 1, "pair_iptm_A_B": 1, "pair_iptm_A_C": 1, "pair_iptm_B_C": 1,
    "pae_median_AA": -1, "pae_min_AA": -1,
    "pae_min_A_to_B": -1, "pae_median_A_to_B": -1, "pae_min_B_to_A": -1, "pae_median_B_to_A": -1,
    "pae_min_A_to_C": -1, "pae_median_A_to_C": -1, "pae_min_B_to_C": -1, "pae_median_B_to_C": -1,
    "plddt_protein_all": 1, "plddt_protein_CA": 1, "plddt_dna_B": 1, "plddt_dna_C": 1, "plddt_dna_all": 1,
    "contacts_lt4": 1, "contacts_lt2": -1, "contacts_lt15": -1, "min_prot_dna_dist": -1,
    "n_contact_res": 1, "n_contact_top_repeat": 1, "n_contact_top_flank": -1,
    "n_pos4_canonical_contact": 1, "n_pos4_code_match_top_strand": 1, "n_pos4_code_match_contacted_base": 1,
}


def compare(rows, a, b, metrics=None):
    """Compare condition a vs b over 5 models each (one seed per condition; models are pseudo-replicates)."""
    metrics = metrics or COMPARE_METRICS
    ra = [r for r in rows if r["condition"] == a]
    rb = [r for r in rows if r["condition"] == b]
    out = {"condition_a": a, "condition_b": b}
    for k in metrics:
        va = [r.get(k) for r in ra if r.get(k) is not None]
        vb = [r.get(k) for r in rb if r.get(k) is not None]
        if len(va) != 5 or len(vb) != 5:
            continue
        ma, mb = float(np.mean(va)), float(np.mean(vb))
        sep = (min(va) > max(vb)) or (max(va) < min(vb))
        n_a_gt_b = int(sum(1 for x in va for y in vb if x > y))
        n_a_lt_b = int(sum(1 for x in va for y in vb if x < y))
        item = dict(mean_a=round(ma, 3), mean_b=round(mb, 3),
                    range_a=[round(float(min(va)), 3), round(float(max(va)), 3)],
                    range_b=[round(float(min(vb)), 3), round(float(max(vb)), 3)],
                    higher_mean=("a" if ma > mb else ("b" if mb > ma else "tie")),
                    complete_separation=bool(sep),
                    n_cross_pairs_a_gt_b=n_a_gt_b, n_cross_pairs_total=25,
                    a_range_outside_b=bool(sep and (min(va) > max(vb))),
                    b_range_outside_a=bool(sep and (max(va) < min(vb))))
        d = DIRECTION.get(k)
        if d is not None:
            item["direction"] = d
            item["a_better_in_n_of_25_pairs"] = int(n_a_gt_b if d > 0 else n_a_lt_b)
            item["identical_overlap"] = bool(not sep and max(min(va), min(vb)) <= min(max(va), max(vb)))
        out[k] = item
    out["exact_permutation_p_one_sided_if_complete_separation"] = round(1 / 252, 5)
    out["exact_permutation_p_two_sided_if_complete_separation"] = round(2 / 252, 5)
    out["note"] = "5 models per condition share one seed per job; models are pseudo-replicates, not biological replicates"
    return out


def phase1_recheck():
    """Re-derive the 33/33 H->G / N->C code matrix from the packaged Phase-1 snapshot."""
    fam = json.load(open(os.path.join(PKG, "data", "phase1", "GCA_964271725.1_representative_families.json")))
    rows = []
    tot_u = tot_m = 0
    for fid in ["FamA_1", "FamA_2", "FamC", "FamB_1", "FamB_2", "FamG", "FamF"]:
        f = fam[fid]
        units = f["units"]
        arr = f["array"]
        n_repeats = len(arr) // 4
        assert n_repeats == len(units), (fid, n_repeats, len(units))
        cells = []
        for k in range(n_repeats):
            u = units[len(units) - 1 - k]              # last unit aligned to first repeat
            pred = code_base(u)
            obs = arr[k * 4 + 2]
            cells.append(dict(repeat_index=k + 1, unit_index_from_nterm=len(units) - k,
                              unit=u, pos4=u[3], pos7=u[6], predicted_3rd_base=pred,
                              observed_3rd_base=obs, match=bool(pred == obs),
                              repeat4=arr[k * 4:(k + 1) * 4]))
        nm = sum(1 for c in cells if c["match"])
        tot_u += len(units)
        tot_m += nm
        rows.append(dict(id=fid, orf=f["orf"], chrom=f["chrom"], strand=f["strand"],
                         orf_len_aa=f["orf_len"], n_units=len(units), n_repeats=n_repeats,
                         units=units, pos4_NtoC="".join(u[3] for u in units),
                         predicted_3rd_5to3="".join(c["predicted_3rd_base"] for c in cells),
                         observed_3rd_5to3="".join(c["observed_3rd_base"] for c in cells),
                         match=f"{nm}/{n_repeats}", match_count=nm, match_frac=round(nm / n_repeats, 4),
                         cells=cells, array=arr, array_rel_to_orf_nt0=[f["array_rel_start"], f["array_rel_end"]],
                         array_genomic_plus=[f["array_genomic_plus_start"], f["array_genomic_plus_end"]],
                         flank_up_10=f["flank_up_10"], flank_down_10=f["flank_down_10"], top40=f["top40"],
                         array_orf_aa_start=f["array_orf_aa_start"], array_len_aa=f["array_len_aa"]))
    assert tot_u == 33 and tot_m == 33, (tot_u, tot_m)
    summary = json.load(open(os.path.join(PKG, "data", "phase1", "summary.json")))
    return dict(
        source="data/phase1/GCA_964271725.1_representative_families.json (Phase-1 snapshot, 2026-12-28 16:55 KST)",
        rule="last unit aligned to first repeat; H -> G; N -> C; N with Thr at unit position 7 -> G",
        families=rows, total_loci=len(rows), total_units=int(tot_u), total_repeats=int(tot_u),
        matched_positions=int(tot_m), match_rate=round(tot_m / tot_u, 4),
        note="re-derived in this script from the packaged Phase-1 snapshot; the same rule is implemented in "
             "research/conjecture-135/scripts/11_representative_families.py",
        consensus_absence=dict(
            consensus="PEV[H/N]RAAVKKYQQKH (6-letter core VKKYQQKH)",
            erebia_disa_relaxed_6frame_hits=35, bupalus_piniaria_relaxed_6frame_hits=31,
            hits_scoring_ge_9_of_15=0, source="docs/phase1-audit-2026-12-28.md §4.1"),
        genomes=summary.get("genomes_scanned"),
        template_circularity=summary.get("template_circularity"),
        prior_audit=summary.get("prior_audit"),
        b_piniaria_partial="18 array-bearing ORFs among 45 PF14214 hits; unit strings close to the printed "
                           "consensus; repeat-array matching only partial (representative 7/10) — [미확인]",
        inputs=summary.get("af3_inputs"),
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                       "research", "conjecture-135"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    assert os.path.isdir(af3_root), af3_root

    input_checks = verify_inputs(af3_root)

    template_dirs = [cond for cond in ORDER
                     if os.path.isdir(os.path.join(af3_root, CONDITIONS[cond]["dir"], "templates"))]
    ma_rows = {}
    cif_files = []
    for cond in ORDER:
        c = CONDITIONS[cond]
        for m in range(5):
            p = os.path.join(af3_root, c["dir"], f"{c['stem']}_model_{m}.cif")
            cif_files.append(p)
            ma_rows[f"{cond}_m{m}"] = sum(1 for l in open(p).read().splitlines() if "_ma_template" in l)
    assert len(template_dirs) == 0 and sum(ma_rows.values()) == 0 and len(cif_files) == 15

    rows, profiles = [], {cond: {"plddt": [], "min_dist_dna": []} for cond in ORDER}
    for cond in ORDER:
        for m in range(5):
            row, prof = analyze_model(af3_root, cond, m)
            rows.append(row)
            profiles[cond]["plddt"].append(prof["plddt"])
            profiles[cond]["min_dist_dna"].append(prof["min_dist_dna"])
    assert len(rows) == 15

    chain_ver = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        chain_ver[cond] = dict(
            input_chain_order=rr[0]["input_chain_order"],
            output_chain_order_by_id=rr[0]["output_chain_order_by_id"],
            chain_map=rr[0]["chain_map"],
            all_5_models_identical=bool(len(set(json.dumps(r["chain_map"], sort_keys=True) for r in rr)) == 1),
            rearranged=bool(rr[0]["chain_order_rearranged"]))

    summaries = condition_summary(rows)

    # residue profiles: condition means across 5 models
    res_profiles = {}
    for cond in ORDER:
        P = np.array(profiles[cond]["plddt"])
        rp = dict(
            plddt_mean=[round(float(x), 2) for x in P.mean(0)],
            plddt_min=[round(float(x), 2) for x in P.min(0)],
            plddt_max=[round(float(x), 2) for x in P.max(0)],
        )
        if CONDITIONS[cond]["has_dna"]:
            Dm = np.array(profiles[cond]["min_dist_dna"])
            rp["min_dist_dna_mean"] = [round(float(x), 2) for x in Dm.mean(0)]
            rp["contact_freq_lt4"] = [round(float(x), 2) for x in (Dm < 4.0).mean(0)]
            rp["contact_freq_lt2"] = [round(float(x), 2) for x in (Dm < 2.0).mean(0)]
            rp["min_dist_dna_per_model"] = [[round(float(v), 2) for v in row] for row in Dm]
        res_profiles[cond] = rp

    comparisons = {
        "native_vs_gcex": compare(rows, "native", "gcex"),
        "native_vs_apo": compare(rows, "native", "apo"),
        "gcex_vs_apo": compare(rows, "gcex", "apo"),
    }

    def cmean(cond, k):
        return summaries[cond]["means"][k]
    delta_vs_apo = {
        "note": "per-condition mean minus apo mean; 5 pseudo-replicated models per condition, single seed each; "
                "unpaired (different seeds) — descriptive branch, not a significance test",
        "plddt_protein_CA": {c: round(cmean(c, "plddt_protein_CA") - cmean("apo", "plddt_protein_CA"), 2)
                             for c in DNA_CONDS},
        "plddt_protein_all": {c: round(cmean(c, "plddt_protein_all") - cmean("apo", "plddt_protein_all"), 2)
                              for c in DNA_CONDS},
        "pae_median_AA": {c: round(cmean(c, "pae_median_AA") - cmean("apo", "pae_median_AA"), 2)
                          for c in DNA_CONDS},
        "ptm": {c: round(cmean(c, "ptm") - cmean("apo", "ptm"), 3) for c in DNA_CONDS},
        "ranking_score": {c: round(cmean(c, "ranking_score") - cmean("apo", "ranking_score"), 3)
                          for c in DNA_CONDS},
        "plddt_protein_CA_detail": {c: dict(cond_mean=cmean(c, "plddt_protein_CA"),
                                            apo_mean=cmean("apo", "plddt_protein_CA"),
                                            delta_mean=round(cmean(c, "plddt_protein_CA") - cmean("apo", "plddt_protein_CA"), 2),
                                            cond_range=summaries[c]["ranges"]["plddt_protein_CA"],
                                            apo_range=summaries["apo"]["ranges"]["plddt_protein_CA"])
                                    for c in DNA_CONDS},
        "direction": {"native": "folded relative to apo (pLDDT up, AA_PAE down)",
                      "gcex": "folded relative to apo identically to native (pLDDT up, AA_PAE down)"},
    }

    # ---- clash analysis
    all_sub2 = [p for r in rows for p in (r["sub2_pairs"] or [])]
    res_counts = Counter(p["protein_res"] for p in all_sub2)
    clash = dict(
        n_models=15, n_models_with_dna=10,
        n_models_has_clash_0=sum(1 for r in rows if r["has_clash"] == 0.0),
        n_models_min_dist_lt2=sum(1 for r in rows if r["min_prot_dna_dist"] is not None and r["min_prot_dna_dist"] < 2.0),
        n_models_min_dist_lt1_5=sum(1 for r in rows if r["min_prot_dna_dist"] is not None and r["min_prot_dna_dist"] < 1.5),
        n_models_sub2_pairs_gt0=sum(1 for r in rows if (r["contacts_lt2"] or 0) > 0),
        total_sub2_pairs=sum(r["contacts_lt2"] or 0 for r in rows),
        total_sub15_pairs=sum(r["contacts_lt15"] or 0 for r in rows),
        by_condition={cond: dict(
            n_models=len([r for r in rows if r["condition"] == cond]),
            has_dna=CONDITIONS[cond]["has_dna"],
            n_models_has_clash_0=sum(1 for r in rows if r["condition"] == cond and r["has_clash"] == 0.0),
            n_models_min_dist_lt2=sum(1 for r in rows if r["condition"] == cond and r["min_prot_dna_dist"] is not None and r["min_prot_dna_dist"] < 2.0),
            n_models_min_dist_lt1_5=sum(1 for r in rows if r["condition"] == cond and r["min_prot_dna_dist"] is not None and r["min_prot_dna_dist"] < 1.5),
            n_models_sub2_pairs_gt0=sum(1 for r in rows if r["condition"] == cond and (r["contacts_lt2"] or 0) > 0),
            sub2_pairs_total=sum(r["contacts_lt2"] or 0 for r in rows if r["condition"] == cond),
            sub15_pairs_total=sum(r["contacts_lt15"] or 0 for r in rows if r["condition"] == cond),
            min_prot_dna_dist_range=rng([r["min_prot_dna_dist"] for r in rows if r["condition"] == cond]),
            sub2_pairs_range=rng([r["contacts_lt2"] for r in rows if r["condition"] == cond]),
            models=[dict(model=r["model"], min_prot_dna_dist=r["min_prot_dna_dist"],
                         contacts_lt2=r["contacts_lt2"], contacts_lt15=r["contacts_lt15"],
                         has_clash=r["has_clash"], min_prot_dna_pair=r["min_prot_dna_pair"])
                    for r in rows if r["condition"] == cond],
        ) for cond in ORDER},
        definition="heavy-atom protein-DNA atom pairs within 2.0 A (AF3 summary has_clash is 0.0 for all 15 models; "
                   "the apo job has no DNA so no protein-DNA pairs). The flag does not detect these overlaps.",
        sub2_pair_residue_counts=dict(res_counts),
        sub2_pair_residue_top=sorted([(int(res), int(n)) for res, n in res_counts.items()],
                                     key=lambda x: (-x[1], x[0]))[:15],
        sub2_residue_top_examples=[dict(protein_res=p["protein_res"], protein_aa=p["protein_aa"],
                                        dna_chain=p["dna_chain"], dna_res=p["dna_res"], dna_comp=p["dna_comp"],
                                        top_pos=p["top_pos"], dist=p["dist"])
                                   for r in rows for p in (r["sub2_pairs"] or [])][:10],
    )

    # ---- ranking_score inversion (apo m0 outranks every DNA complex model)
    rank_by_cond = {cond: [dict(model=r["model"], ranking_score=r["ranking_score"], ptm=r["ptm"], iptm=r["iptm"])
                           for r in rows if r["condition"] == cond] for cond in ORDER}
    apo_max = max(r["ranking_score"] for r in rows if r["condition"] == "apo")
    nat_max = max(r["ranking_score"] for r in rows if r["condition"] == "native")
    gcx_max = max(r["ranking_score"] for r in rows if r["condition"] == "gcex")
    dna_scores = [r["ranking_score"] for r in rows if r["condition"] in DNA_CONDS]
    rank_trap = dict(
        by_condition=rank_by_cond,
        max_by_condition={"native": nat_max, "gcex": gcx_max, "apo": apo_max},
        apo_m0_ranking_score=float([r for r in rows if r["condition"] == "apo" and r["model"] == 0][0]["ranking_score"]),
        n_dna_models_beaten_by_apo_m0=int(sum(1 for x in dna_scores if x < apo_max)),
        n_dna_models=len(dna_scores),
        highest_model_overall=dict(condition="apo", model=0, ranking_score=apo_max),
        note="the single highest AF3 ranking_score among the 15 models belongs to the apo (DNA-free) model m0 "
             "(0.45), above the best native dsDNA complex (0.40) and the best G/C-exchanged complex (0.37); "
             "ranking-based model selection would pick the ligand-free model.",
    )

    # ---- contact-slip summary (pos4 H/N readout)
    slip = dict(
        definition="for each of the five pos4 residues (4 N, 19 H, 34 N, 49 H, 64 H) the nearest DNA base "
                   "(sidechain heavy atom vs base ring atom, either strand) is mapped to its top-strand coordinate; "
                   "canonical alignment: residue 4 <-> top 29, 19 <-> 25, 34 <-> 21, 49 <-> 17, 64 <-> 13.",
        canonical_top_positions=[CANONICAL_TOP_POS[r] for r in POS4_RESIDUES],
        canonical_expected_top_bases_native=[top_base(DNA["native"]["top"], CANONICAL_TOP_POS[r]) for r in POS4_RESIDUES],
        canonical_expected_top_bases_gcex=[top_base(DNA["gcex"]["top"], CANONICAL_TOP_POS[r]) for r in POS4_RESIDUES],
        code_expected="".join(CODE_EXPECTED_BY_RES[r] for r in POS4_RESIDUES),
        per_model={f"{r['condition']}_m{r['model']}": dict(
            nearest_top_positions=r["pos4_nearest_top_positions"],
            offsets_vs_canonical=r["pos4_offsets_vs_canonical"],
            slope=r["pos4_register_slope"], polarity=r["pos4_polarity"],
            n_canonical_contact=r["n_pos4_canonical_contact"],
            n_code_match_top_strand=r["n_pos4_code_match_top_strand"],
            n_code_match_contacted_base=r["n_pos4_code_match_contacted_base"],
            n_nearest_at_canonical=r["n_pos4_nearest_at_canonical"],
            nearest=[dict(res=q["res"], aa=q["aa"],
                          chain=q["nearest_sidechain_base"]["chain"],
                          dna_res=q["nearest_sidechain_base"]["dna_res"],
                          top_pos=q["nearest_sidechain_base"]["top_pos"],
                          contacted_base=q["nearest_sidechain_base"]["contacted_base"],
                          top_base=q["nearest_sidechain_base"]["top_base"],
                          dist=q["nearest_sidechain_base"]["dist"])
                     for q in r["pos4_readout"]],
            contacts_lt4=[dict(res=q["res"], aa=q["aa"],
                               hits=[f'{h["chain"]}{h["dna_res"]}{h["contacted_base"]}@top{h["top_pos"]}({h["dist"]})'
                                     for h in q["contacts_lt4"]])
                          for q in r["pos4_readout"]],
        ) for r in rows if r["condition"] in DNA_CONDS},
        totals=dict(
            n_pos4_residue_model_pairs=50,
            n_canonical_contact=sum(r["n_pos4_canonical_contact"] or 0 for r in rows),
            n_code_match_top_strand=sum(r["n_pos4_code_match_top_strand"] or 0 for r in rows),
            n_code_match_contacted_base=sum(r["n_pos4_code_match_contacted_base"] or 0 for r in rows),
            n_models_parallel_to_top_strand=sum(1 for r in rows if r["pos4_polarity"] == "parallel_to_top_strand"),
            n_models_antiparallel_to_top_strand=sum(1 for r in rows if r["pos4_polarity"] == "antiparallel_to_top_strand"),
        ),
    )

    # ---- base pairing summary
    bp_summary = {cond: dict(
        n_bp=[r["base_pairing"]["n_bp"] for r in rows if r["condition"] == cond][0],
        n_paired_min_base_lt4A_range=rng([r["base_pairing"]["n_paired_min_base_lt4A"] for r in rows if r["condition"] == cond]),
        n_paired_wc_hbond_lt4A_range=rng([r["base_pairing"]["n_paired_wc_hbond_lt4A"] for r in rows if r["condition"] == cond]),
        mean_min_base_dist_range=rng([r["base_pairing"]["mean_min_base_dist"] for r in rows if r["condition"] == cond]),
        max_min_base_dist_range=rng([r["base_pairing"]["max_min_base_dist"] for r in rows if r["condition"] == cond]),
    ) for cond in DNA_CONDS}

    phase1 = phase1_recheck()
    uval = json.load(open(os.path.join(PKG, "data", "phase1", "inputs_validation.json")))
    unexecuted = []
    for fn, name, seed, note in [
        ("af3_135_reversed_array_native_dsDNA.json", "CONJ135_reversed_array_native_dsDNA", "135003",
         "array reversed (U5->U1) + native dsDNA — NOT EXECUTED"),
        ("af3_135_unitswap_array_native_dsDNA.json", "CONJ135_unitswap_array_native_dsDNA", "135004",
         "unit-swap [U2,U1,U4,U3,U5] + native dsDNA — NOT EXECUTED"),
        ("af3_135_HNmutant_array_native_dsDNA.json", "CONJ135_HNmutant_array_native_dsDNA", "135005",
         "H<->N mutant array + native dsDNA — NOT EXECUTED"),
    ]:
        p = os.path.join(PKG, "inputs", "not_executed", fn)
        unexecuted.append(dict(file="inputs/not_executed/" + fn, name=name, seed=seed, executed=False,
                               sha256=sha256(p), note=note))
    unexec = dict(executed_inputs=[INPUT_JSON[c] for c in ORDER], not_executed_inputs=unexecuted,
                  inputs_validation_n_files=uval.get("n_files"), inputs_validation_n_ok=uval.get("n_ok"),
                  inputs_validation_errors=int(uval.get("errors_count", 0)))

    page = json.load(open(os.path.join(os.path.dirname(os.path.dirname(PKG)), "research", "conjecture-135",
                                       "raw", "page_135_live.json")))
    body = page.get("body", {})
    conjecture = dict(
        id=str(page.get("id")), version=page.get("version"), status=page.get("status"),
        released_at=page.get("released_at"), content_sha256=page.get("content_sha256"),
        title=body.get("title"), url="https://conjectures.claude.com/genome-gazing/135",
        card=body.get("card"), related=body.get("related"),
        page_bytes=os.path.getsize(os.path.join(os.path.dirname(os.path.dirname(PKG)), "research",
                                                "conjecture-135", "raw", "page_135_live.json")),
        page_md5="aa9b6d8a6156b13241329357cf8f87b9")

    verified = dict(
        update=UPDATE_TS,
        package="conj135-helitron-15aa-audit",
        version="1.0.0",
        conjecture=conjecture,
        protein=dict(name="E. disa FamA_1 75-aa unit array (5 x 15 aa); ORF OZ186320.1|-|2|5650704|5651738",
                     organism="Erebia disa", assembly="GCA_964271725.1", length=75,
                     sequence=PROTEIN, units=UNITS, unit_start_1based=UNIT_START,
                     pos4_residues=POS4_RESIDUES, code_expected_3rd_5to3="".join(CODE_EXPECTED),
                     code_expected_by_res={str(k): v for k, v in CODE_EXPECTED_BY_RES.items()},
                     canonical_alignment_top_pos={str(k): v for k, v in CANONICAL_TOP_POS.items()},
                     sha256=sha256(os.path.join(PKG, "inputs", "af3_135_native_array_native_dsDNA.json"))),
        dna=dict(
            native=dict(top=DNA["native"]["top"], bottom=DNA["native"]["bottom"],
                        flank5=DNA["native"]["top"][:10], repeat=DNA["native"]["top"][10:30],
                        flank3=DNA["native"]["top"][30:],
                        third_bases_5to3="".join(top_base(DNA["native"]["top"], p) for p in THIRD_BASE_TOP_POS),
                        third_base_top_positions=THIRD_BASE_TOP_POS),
            gcex=dict(top=DNA["gcex"]["top"], bottom=DNA["gcex"]["bottom"],
                      flank5=DNA["gcex"]["top"][:10], repeat=DNA["gcex"]["top"][10:30],
                      flank3=DNA["gcex"]["top"][30:],
                      third_bases_5to3="".join(top_base(DNA["gcex"]["top"], p) for p in THIRD_BASE_TOP_POS),
                      third_base_top_positions=THIRD_BASE_TOP_POS),
            note="top strand (chain B) 5'->3' = 10-nt 5' flank + 20-nt 4-bp repeat array + 10-nt 3' flank; "
                 "bottom strand (chain C) = reverse complement; the G/C-exchanged array inverts the third base "
                 "of every repeat (G<->C), predicted third bases remain the protein's code (CGCGG in U1..U5 order = "
                 "GGCGC 5'->3').",
            native_third_bases_match_code=bool("".join(top_base(DNA["native"]["top"], p) for p in THIRD_BASE_TOP_POS)
                                               == "".join(reversed(CODE_EXPECTED))),
            gcex_third_bases_match_code=bool("".join(top_base(DNA["gcex"]["top"], p) for p in THIRD_BASE_TOP_POS)
                                             == "".join(reversed(CODE_EXPECTED))),
        ),
        af3_design=dict(
            n_conditions=3, n_models_per_condition=5, n_models_total=15,
            all_useStructureTemplate_false=all(v["useStructureTemplate"] is False for v in input_checks.values()),
            n_template_dirs=len(template_dirs), ma_template_rows_total=int(sum(ma_rows.values())),
            ma_template_rows_by_model=ma_rows,
            conditions={cond: dict(dir=CONDITIONS[cond]["dir"], job=CONDITIONS[cond]["job"],
                                   seed=CONDITIONS[cond]["seed"], has_dna=CONDITIONS[cond]["has_dna"],
                                   dna_top=CONDITIONS[cond]["dna_top"], dna_bottom=CONDITIONS[cond]["dna_bottom"],
                                   label=CONDITIONS[cond]["label"], input_json=CONDITIONS[cond]["input_json"],
                                   expected_tokens=CONDITIONS[cond]["expected_tokens"],
                                   output_chain_order_by_id=chain_ver[cond]["output_chain_order_by_id"],
                                   input_chain_order=chain_ver[cond]["input_chain_order"],
                                   chain_map=chain_ver[cond]["chain_map"],
                                   rearranged=chain_ver[cond]["rearranged"]) for cond in ORDER},
            unexecuted=unexec,
        ),
        input_checks=input_checks,
        chain_verification=dict(
            rule="every model: chain A CA-sequence == 75-aa FamA_1 array; chain B P-sequence == job dna_top "
                 "(40 nt); chain C P-sequence == job dna_bottom (40 nt) for the two dsDNA jobs; token counts "
                 "asserted against full_data (A=75, B=40, C=40; apo A=75); atom counts from mmCIF == full_data "
                 "atom_chain_ids (A=628).",
            n_models_verified=15, all_verified=True,
            rearrangement=chain_ver,
            rearrangement_note="Output chain order matches the submitted order in all three jobs: A = protein "
                               "(75 aa), B = DNA top strand (40 nt), C = DNA bottom strand (40 nt); apo has A only. "
                               "No chains were reordered by AF3 in this set."),
        models=rows,
        ranges_means=summaries,
        comparisons=comparisons,
        delta_vs_apo=delta_vs_apo,
        clash_analysis=clash,
        ranking_score_inversion=rank_trap,
        pos4_contact_slip=slip,
        base_pairing=bp_summary,
        residue_profiles=res_profiles,
        phase1=phase1,
        hashes=dict(input_files={v["condition"]: dict(file=v["input_file"], sha256=v["input_sha256"])
                                 for v in input_checks.values()},
                    phase1_files={fn: sha256(os.path.join(PKG, "data", "phase1", fn))
                                  for fn in sorted(os.listdir(os.path.join(PKG, "data", "phase1")))}),
    )

    out_path = os.path.join(RESULTS, "verified_numbers.json")
    json.dump(verified, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("wrote", out_path, os.path.getsize(out_path), "bytes")

    # ---- CSV: 15-model table
    csv_path = os.path.join(RESULTS, "af3_15model_table.csv")
    with open(csv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["condition", "short", "model", "seed", "iptm", "ptm", "ranking_score", "has_clash",
                    "fraction_disordered", "pair_iptm_A_B", "pair_iptm_A_C", "pair_iptm_B_C",
                    "pae_median_AA", "pae_min_AA",
                    "pae_min_A_to_B", "pae_median_A_to_B", "pae_min_A_to_C", "pae_median_A_to_C",
                    "pae_min_B_to_C", "pae_median_B_to_C",
                    "plddt_protein_all", "plddt_protein_CA", "plddt_dna_B", "plddt_dna_C", "plddt_dna_all",
                    "contacts_lt4", "contacts_lt2", "contacts_lt15", "min_prot_dna_dist", "n_contact_res",
                    "n_contact_top_repeat", "n_contact_top_flank",
                    "n_pos4_canonical_contact", "n_pos4_code_match_top_strand",
                    "n_pos4_code_match_contacted_base", "pos4_register_slope", "pos4_polarity",
                    "n_wc_paired", "chain_order"])
        for r in rows:
            w.writerow([r["condition"], r["short"], r["model"], r["seed"], r["iptm"], r["ptm"],
                        r["ranking_score"], r["has_clash"], r["fraction_disordered"],
                        r["pair_iptm_A_B"], r["pair_iptm_A_C"], r["pair_iptm_B_C"],
                        r["pae_median_AA"], r["pae_min_AA"],
                        r["pae_min_A_to_B"], r["pae_median_A_to_B"], r["pae_min_A_to_C"], r["pae_median_A_to_C"],
                        r["pae_min_B_to_C"], r["pae_median_B_to_C"],
                        r["plddt_protein_all"], r["plddt_protein_CA"], r["plddt_dna_B"], r["plddt_dna_C"],
                        r["plddt_dna_all"], r["contacts_lt4"], r["contacts_lt2"], r["contacts_lt15"],
                        r["min_prot_dna_dist"], r["n_contact_res"], r["n_contact_top_repeat"],
                        r["n_contact_top_flank"], r["n_pos4_canonical_contact"],
                        r["n_pos4_code_match_top_strand"], r["n_pos4_code_match_contacted_base"],
                        r["pos4_register_slope"], r["pos4_polarity"],
                        (r["base_pairing"]["n_paired_wc_hbond_lt4A"] if r["base_pairing"] else ""),
                        ">".join(r["output_chain_order_by_id"])])
    print("wrote", csv_path)

    # ---- CSV: pos4 contact-slip map (50 rows)
    csv_path2 = os.path.join(RESULTS, "pos4_contact_slip_map.csv")
    with open(csv_path2, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["condition", "model", "res", "aa", "unit_index", "code_expected", "canonical_top_pos",
                    "canonical_top_base", "nearest_chain", "nearest_dna_res", "nearest_top_pos",
                    "nearest_contacted_base", "nearest_top_base", "nearest_dist",
                    "contact_top_positions_lt4", "canonical_contact", "code_match_top_strand",
                    "code_match_contacted_base", "model_register_slope", "model_polarity"])
        for r in rows:
            if r["condition"] not in DNA_CONDS:
                continue
            for q in r["pos4_readout"]:
                nb = q["nearest_sidechain_base"]
                w.writerow([r["condition"], r["model"], q["res"], q["aa"], q["unit_index"], q["code_expected"],
                            q["canonical_top_pos"], q["canonical_top_base"],
                            nb["chain"], nb["dna_res"], nb["top_pos"], nb["contacted_base"], nb["top_base"],
                            nb["dist"], ";".join(str(x) for x in q["contact_top_positions_lt4"]),
                            q["canonical_contact"], q["code_match_top_strand"], q["code_match_contacted_base"],
                            r["pos4_register_slope"], r["pos4_polarity"]])
    print("wrote", csv_path2)

    # ---- CSV: per-residue profile (75 rows)
    csv_path3 = os.path.join(RESULTS, "per_residue_plddt_min_dist.csv")
    with open(csv_path3, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["residue", "aa", "unit_index", "pos_in_unit",
                    "plddt_mean_native", "plddt_mean_gcex", "plddt_mean_apo",
                    "min_dist_dna_native", "min_dist_dna_gcex"])
        for i in range(75):
            w.writerow([i + 1, PROTEIN[i], i // 15 + 1, i % 15 + 1,
                        res_profiles["native"]["plddt_mean"][i],
                        res_profiles["gcex"]["plddt_mean"][i],
                        res_profiles["apo"]["plddt_mean"][i],
                        res_profiles["native"]["min_dist_dna_mean"][i],
                        res_profiles["gcex"]["min_dist_dna_mean"][i]])
    print("wrote", csv_path3)

    # ---- console summary
    print("models:", len(rows), "| templates dirs:", len(template_dirs),
          "| _ma_template rows:", sum(ma_rows.values()))
    print("\n== ranges ==")
    for cond in ORDER:
        s = summaries[cond]
        print(f"{cond:7s} CA {s['ranges']['plddt_protein_CA']} all {s['ranges']['plddt_protein_all']} "
              f"AA_PAEmed {s['ranges']['pae_median_AA']} pTM {s['ranges']['ptm']} rank {s['ranges']['ranking_score']} "
              f"cpAB {s['ranges']['pair_iptm_A_B']} cpAC {s['ranges']['pair_iptm_A_C']} "
              f"PAE A->B min/med {s['ranges']['pae_min_A_to_B']}/{s['ranges']['pae_median_A_to_B']} "
              f"A->C {s['ranges']['pae_min_A_to_C']}/{s['ranges']['pae_median_A_to_C']} "
              f"DNA {s['ranges']['plddt_dna_all']}")
    print("\n== delta vs apo ==", delta_vs_apo["plddt_protein_CA"], delta_vs_apo["pae_median_AA"], delta_vs_apo["ptm"])
    print("== clash ==", clash["n_models_has_clash_0"], clash["n_models_min_dist_lt2"], clash["n_models_min_dist_lt1_5"],
          clash["total_sub2_pairs"], clash["total_sub15_pairs"])
    print("== ranking ==", rank_trap["by_condition"])
    print("== pos4 slip totals ==", slip["totals"])
    print("== base pairing ==", bp_summary)
    print("== phase1 ==", phase1["matched_positions"], "/", phase1["total_units"], "loci", phase1["total_loci"])


if __name__ == "__main__":
    main()
