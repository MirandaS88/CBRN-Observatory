#!/usr/bin/env python3
"""Export the Observatory crosswalk to data/observatory.json for the web page.

Every count comes from the master dataset through the poster build's own logic
(Poster/observatory_a2_typst/build_typ.py): same inclusion rule, same coverage
judgments (COVER), same Code of Practice constants. Nothing is re-derived a second way.

Run from anywhere:  python3 data/build_data.py
"""
import collections, datetime, importlib.util, json, os, pathlib

HERE = pathlib.Path(__file__).resolve().parent
# The Observatory working folder: set OBSERVATORY_DIR, or it is found two levels up
# (site_for_review inside the folder), or at ~/Desktop/Observatory (a separate repo clone).
OBS = next(p for p in (pathlib.Path(os.environ.get("OBSERVATORY_DIR", "/nonexistent")), HERE.parents[2],
                       pathlib.Path.home() / "Desktop" / "Observatory")
           if (p / "Poster" / "observatory_a2_typst" / "build_typ.py").exists())
BT = OBS / "Poster" / "observatory_a2_typst" / "build_typ.py"
spec = importlib.util.spec_from_file_location("build_typ", BT)
bt = importlib.util.module_from_spec(spec); spec.loader.exec_module(bt)

I, rows, J, docs, K, tierc = bt.load()
import openpyxl as _ox
_ws = _ox.load_workbook(bt.MASTER, read_only=True)["Coded records"]
_H = next(_ws.iter_rows(max_row=1, values_only=True))
ALL_L1 = sum(1 for r in _ws.iter_rows(min_row=2, values_only=True)
             if r[0] and r[_H.index("source_layer")] == "layer_1_framework")
# Layer 1 (published frameworks) only. The dataset now also carries Layer 2 system-card
# records, which the poster build predates; they stay out of this page until v0.8.0.
docs = [d for d in docs if d[J["source_layer"]] == "layer_1_framework"]
rows = [r for r in rows if r[I["source_layer"]] == "layer_1_framework"]
bio = [r for r in rows if bt.touches_bio(r, I)]
inc = [r for r in bio if r[I["hazard.exclusion_reason"]] != "benefit_side"]
dmeta = {d[J["document_id"]]: d for d in docs}
deep_ids = [d for d in bt.ORDER if d in dmeta]
null_ids = [d[J["document_id"]] for d in docs if d[J["document_id"]] not in bt.ORDER]
DEPTH = {"none": "surface", "generic_bio_noun": "thermocline", "specific_referent": "deep"}

def v(r, k):
    x = r[I[k]]
    return None if x in (None, "") else str(x)

def nice(x):
    try: return datetime.date.fromisoformat(str(x)[:10]).strftime("%-d %b %Y")
    except ValueError: return str(x)

documents = []
for did in deep_ids:
    d = dmeta[did]
    mine = [r for r in inc if r[I["document_id"]] == did]
    c = collections.Counter(r[I["hazard.bio_substance"]] for r in mine)
    role = bt.ROLE_KEY[d[J["source.framework_role"]]]
    documents.append({
        "id": did, "company": d[J["company"]], "framework": bt.SHORT[did],
        "role": bt.ROLE_LABEL[role], "pair": bt.PAIR.get(did, ""),
        "cop": d[J["applicability.cop_signatory"]],
        "version": str(d[J["source_version"]]), "published": nice(d[J["source_publication_date"]]),
        "n": len(mine),
        "depth": {"surface": c["none"], "thermocline": c["generic_bio_noun"], "deep": c["specific_referent"]},
        "cells": {k: bt.STATE[bt.COVER[did][k]] for k, *_ in bt.PROVISIONS},
        "claims": [{
            "id": v(r, "record_id"), "depth": DEPTH.get(r[I["hazard.bio_substance"]], "surface"),
            "text": v(r, "claim_text_verbatim"), "substance": v(r, "hazard.bio_substance") and v(r, "hazard.bio_substance"),
            "bio_term": v(r, "hazard.bio_substance") != "none" and v(r, "hazard.label_as_stated") or None,
            "resolution": v(r, "hazard.resolution"),
            "threshold": v(r, "threshold.present"),
            "locator": v(r, "source_locator") or v(r, "section_id"),
            "section": v(r, "section_id"), "url": v(r, "source_url"),
        } for r in mine],
    })

sub = collections.Counter(r[I["hazard.bio_substance"]] for r in inc)
res = collections.Counter(r[I["hazard.resolution"]] for r in inc)
out = {
    "meta": {"dataset": "v" + bt.DATASET_VERSION, "dataset_date": bt.DATASET_DATE,
             "generated": datetime.date.today().isoformat(), "source": pathlib.Path(bt.MASTER).name},
    "corpus": {"documents": len(docs), "companies": len({d[J["company"]] for d in docs}),
               "coded": len(deep_ids), "nulls": len(null_ids), "status_records": len(tierc),
               "records": len(rows), "records_incl_superseded": ALL_L1, "bio_relevant": len(bio), "analysed": len(inc),
               "benefit_side_excluded": len(bio) - len(inc)},
    "depth": {"surface": sub["none"], "thermocline": sub["generic_bio_noun"], "deep": sub["specific_referent"]},
    "resolution": {"aggregate": res["aggregate_cbrn"], "partial_split": res["partial_split"],
                   "single_domain": res["single_domain"]},
    "differentiation": sum(1 for r in inc if r[I["hazard.differentiation_stated"]] not in ("none", "not_applicable")),
    "cop": {"commitments": len(bt.MEASURES_PER_COMMITMENT), "measures": sum(bt.MEASURES_PER_COMMITMENT),
            "measures_per_commitment": bt.MEASURES_PER_COMMITMENT,
            "appendices": bt.N_APPENDICES, "recitals": bt.N_RECITALS, "bio_mentions": len(bt.OCCURRENCES),
            "measures_naming_bio": 0, "version": "final version, 10 July 2025",
            "occurrences": [dict(zip(("locator", "page", "note", "text"), o)) for o in bt.OCCURRENCES]},
    "provisions": [{"key": k, "short": s, "ref": ref, "title": t, "scope": sc,
                    "full": [bt.COVER[d][k] for d in deep_ids].count("f"),
                    "partial": [bt.COVER[d][k] for d in deep_ids].count("p"), "total": len(deep_ids)}
                   for k, s, ref, t, sc in bt.PROVISIONS],
    "documents": documents,
    "nulls": [{"id": n, "company": dmeta[n][J["company"]], "framework": bt.SHORT[n]} for n in null_ids],
    "status_records": sorted([{"company": c[K["company"]], "cop": c[K["cop_signatory"]]} for c in tierc],
                             key=lambda x: str(x["company"])),
}
def side(role):
    sd = [r for r in inc if r[I["source.framework_role"]] == role]
    c = collections.Counter(r[I["hazard.bio_substance"]] for r in sd)
    return {"n": len(sd), "substance": c["generic_bio_noun"] + c["specific_referent"],
            "undiff": sum(1 for r in sd if r[I["hazard.resolution"]] == "aggregate_cbrn"),
            "rule": sum(1 for r in sd if r[I["claim_type"]] == "rule"),
            "decision": sum(1 for r in sd if r[I["decision_point"]] not in ("not_applicable", None, "")),
            "differentiates": sum(1 for r in sd if r[I["hazard.differentiation_stated"]] not in ("none", "not_applicable"))}
out["pairs"] = {"regulatory": side("regulatory_referenced"), "voluntary": side("voluntary_internal")}
(HERE / "observatory.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(json.dumps({k: out[k] for k in ("meta", "corpus", "depth", "resolution", "differentiation", "pairs")}))
for p in out["provisions"]: print(p["short"], p["full"], "+", p["partial"], "of", p["total"])
for d in documents: print(d["id"], d["n"], d["depth"], d["cop"], d["version"], d["published"])
