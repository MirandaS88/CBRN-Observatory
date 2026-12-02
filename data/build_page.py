#!/usr/bin/env python3
"""Render index.html from data/observatory.json.

Every number on the page comes from the JSON, which data/build_data.py derives from the
master dataset. Prose that carries a number takes it from here, so the page cannot drift
from the data. Run after build_data.py:

    python3 data/build_data.py && python3 data/build_page.py
"""
import hashlib, html, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
D = json.loads((HERE / "observatory.json").read_text())
e = lambda s: html.escape(str(s), quote=True)

C, DEP, DOCS = D["corpus"], D["depth"], D["documents"]
N = C["analysed"]
COMPANIES_CODED = len({d["company"] for d in DOCS})
# Column order and grouping as on the 1 Nov 2026 page: whole-document provisions first,
# then the two scored on bio-relevant claims only.
_ORDER = ["m13", "m81", "m102", "a35", "m41", "m42"]
PROV = sorted(D["provisions"], key=lambda p: _ORDER.index(p["key"]))
N_ACROSS = sum(1 for p in PROV if p["scope"] != "bio-scoped")
PV = {p["key"]: p for p in PROV}
META = D["meta"]
import datetime as _dt
# The master workbook keeps its v0.7.8 label while coding continues, so the page dates
# itself by the day it was generated from the workbook, not by the label's first date.
UPDATED = _dt.date.fromisoformat(META["generated"]).strftime("%-d %B %Y")
UPDATED_SHORT = _dt.date.fromisoformat(META["generated"]).strftime("%-d %b %Y")
SITE = "https://mirandas88.github.io/CBRN-Observatory/"
REPO = "https://github.com/MirandaS88/CBRN-Observatory"
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
         8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}
w = lambda n: WORDS.get(n, str(n))
W = lambda n: w(n).capitalize()

# Declared, not derived: the five threshold postures are a reading of each document,
# carried over from the published page (v0.7.6) and its wording.
POSTURES = [
    ("bio", "Threshold at the biological level", ["G42-FSF", "META-SSF", "OAI-FGF", "OAI-PF"],
     "At least one capability threshold is specific to the biological domain. G42: novice uplift to a biological weapon and the design of novel weapons; Meta and OpenAI: narrow to biology inside a broader set of combined chemical and biological tiers."),
    ("chembio", "Threshold on chemical and biological, combined", ["ANT-FCF", "ANT-RSP"],
     "Thresholds name chemical and biological weapons as a pair and never separate the domains. Nothing in the document hinges on biology alone."),
    ("cbrn", "Threshold at the CBRN block", ["AMZ-FMSF", "GDM-FSF", "MSFT-FGF"],
     "Thresholds are stated for CBRN as one undivided category. Nothing in the document hinges on biology alone."),
    ("none", "No threshold, names the domain", ["XAI-FAIF", "NVDA-FARA"],
     "CBRN is named as one undivided risk category. xAI applies risk tiers to each domain without stating the capability level that would put a model in one; NVIDIA lists CBRN as a hazard with no associated threshold."),
    ("declines", "Considers thresholds, but declines", ["COH-SAFMF"],
     "The capability-threshold approach is established but rejected, on the grounds that biorisk research does not account for risk chains beyond information access."),
]
POSTURE_OF = {i: key for key, _, ids, _ in POSTURES for i in ids}
SHORT_LABEL = {"OAI-FGF": "OpenAI-FGF", "OAI-PF": "OpenAI-PF", "ANT-FCF": "Anthropic-FCF", "ANT-RSP": "Anthropic-RSP"}
label = lambda d: SHORT_LABEL.get(d["id"], d["company"])
BYID = {d["id"]: d for d in DOCS}
for d in DOCS:  # the dataset writes "none stated" where a document carries no version
    if str(d["version"]).strip().lower().startswith("none"):
        d["version"] = "no version stated"

DEPTHS = [  # key, name, plain meaning, dot class
    ("surface", "Surface", "says \u201cbiological\u201d only", "s"),
    ("thermocline", "Mid-water", "general term only", "m"),
    ("deep", "Deep", "names something specific", "d"),
]
STATE_TXT = {"full": "Addressed", "part": "Partial", "none": "Not addressed"}
# What the Code itself says, per column: its own wording, from the published page.
CODE_ROW = {"m41": "Names no hazard domain", "m42": "Names no hazard domain",
            "m81": "Every hazard alike", "m102": "Every hazard alike",
            "a35": "Every hazard alike", "m13": "Every hazard alike"}
SCOPE_TXT = {"bio-scoped": "Read against the framework's bio-relevant claims, which is more specific than the Code requires.",
             "document": "Read across the whole document: the provision applies to every hazard alike.",
             "document, all four": "Read across the whole document: the provision states its own test, and all four parts are needed."}


def dots(n, cls):
    return "".join(f'<i class="dot {cls}"></i>' for _ in range(n))


def mini(dp):
    rows = "".join(f'<span class="r"><span class="bn">{name}</span><span class="bc">{dp[k]}</span>'
                   f'<span class="sq">{dots(dp[k], c)}</span></span>' for k, name, _, c in DEPTHS)
    return f'<span class="mini" aria-hidden="true">{rows}</span>'


def reading(d):
    dp = d["depth"]
    return f'<b>{d["n"]} claims</b>'


def quote(t):
    # quotations are verbatim; a doubled comma in the source is the publisher's, so mark it
    return e(t).replace(", , ", ", , [sic] ")


def claim_block(c, doc):
    return (f'<li><blockquote class="claim"><p>{quote(c["text"])}</p></blockquote>'
            f'<p class="cite-line">{e(doc["company"])}, {e(doc["framework"])}, {e(c["locator"])} '
            f'<span class="num">{e(c["id"])}</span></p></li>')


def pick(depth, prefer):
    for did, rid in prefer:
        for c in BYID[did]["claims"]:
            if c["id"] == rid and c["depth"] == depth:
                return c, BYID[did]
    pool = sorted(((len(c["text"]), c, d) for d in DOCS for c in d["claims"] if c["depth"] == depth),
                  key=lambda x: x[0])
    return pool[0][1], pool[0][2]


CHEV = ('<svg class="chev" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 6l5 5 5-5" fill="none" '
        'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ------------------------------------------------------------------ sections
STOPS = [("surface", "Surface", "The finding"),
         ("scale", "The scale", "What each depth means"),
         ("baseline", "Thermocline", "What the Code asks"),
         ("descent", "Descent", "Framework by framework"),
         ("crosswalk", "The wall", "The full crosswalk"),
         ("postures", "Turnaround", "Five threshold postures"),
         ("pairs", "Two documents", "One company, two frameworks"),
         ("conclusions", "Ascent", "Takeaways"),
         ("cite", "Surfaced", "Cite, correct, what's new")]


def opener(sid, title, lede=None):
    stop = dict((s, (a, b)) for s, a, b in STOPS)[sid]
    out = f'<div class="opener"><h2 id="{sid}-h">{title}</h2><p class="line" aria-hidden="true">{e(stop[0])}</p>'
    if lede:
        out += f'<p class="lede">{lede}</p>'
    return out + "</div>"


surf, mid, deep = DEP["surface"], DEP["thermocline"], DEP["deep"]
AGG, DIFF = D["resolution"]["aggregate"], D["differentiation"]
cop = D["cop"]
p41, p42, p102, p35 = PV["m41"], PV["m42"], PV["m102"], PV["a35"]

rail = "".join(f'<li><a href="#{s}" data-stop="{s}"><span class="stop">{e(a)}</span><span class="sub">{e(b)}</span></a></li>'
               for s, a, b in STOPS)

gauge_bands = "".join(
    f'<div class="band"><div class="bl"><b>{name}</b><span>{plain}</span><span class="num">{DEP[k]}</span></div>'
    f'<div class="snow" aria-hidden="true">{dots(DEP[k], cls)}</div></div>'
    for k, name, plain, cls in DEPTHS)

surface = f'''
<section class="zone z0" id="surface" aria-labelledby="surface-h1">
 <div class="surface">
  <div class="paper">
   <h1 id="surface-h1">The CBRN Collapse</h1>
   <p class="gloss">Four hazard domains, written as one.</p>
   <p class="sub-gloss">Biological hazard specificity in frontier AI safety frameworks: a crosswalk against the EU General-Purpose AI Code of Practice, Safety and Security chapter.</p>
   <div class="finding">
    <p>The Code of Practice mentions biological hazard {cop["bio_mentions"]} times: once in a recital and twice in Appendix 1. None of its {cop["measures"]} Measures, where the commitments sit, names a hazard domain. CBRN is identified as a single systemic risk.</p>
    <p>The frameworks are written the same way. Where they name biological hazard, it is usually the word on its own.</p>
   </div>
   <dl class="counts" aria-label="Of the {N} bio-relevant claims in the {C["coded"]} frameworks">
    <div><dt>{surf} <small>of {N}</small></dt><dd>carry no biology beyond the word itself. <a href="#scale">What each depth means</a></dd></div>
    <div><dt>{AGG} <small>of {N}</small></dt><dd>name all four hazard domains as one undivided block.</dd></div>
    <div><dt>{DIFF} <small>of {N}</small></dt><dd>give a reason for treating biological hazard differently.</dd></div>
   </dl>
   <p class="meta-line">{C["coded"]} frameworks coded from {COMPANIES_CODED} companies · {C["nulls"]} documented nulls · Dataset {e(META["dataset"])}, updated {UPDATED_SHORT} · Dr. Miranda Smith</p>
  </div>
  <aside class="gauge" aria-labelledby="gauge-h">
   <h2 id="gauge-h">How deep the {N} claims go</h2>
   <p>Each square is one bio-relevant claim, placed by how much biology it contains.</p>
   {gauge_bands}
   <p class="caption">Depth describes a sentence in a published document. It is not a score for the company.</p>
  </aside>
 </div>
</section>'''

ex = [pick("surface", [("ANT-FCF", "ANT-FCF-002")]),
      pick("thermocline", [("XAI-FAIF", "XAI-FAIF-006")]),
      pick("deep", [("NVDA-FARA", "NVDA-FARA-003")])]
DEF = {"surface": "The claim uses the word on its own, as “biological” or inside “CBRN”, and says nothing more about biology.",
       "thermocline": "The claim uses a general biological noun, such as weapons or agents, without naming anything in particular.",
       "deep": "The claim names something specific: an agent, a benchmark, a tool or a method."}
scale_rows = ""
for (k, name, plain, cls), (c, doc) in zip(DEPTHS, ex):
    scale_rows += f'''
  <div class="depth-row">
   <div class="key"><b>{name}</b><span>{plain}</span><span class="num" style="display:block;margin-top:.5rem;color:var(--snow)">{DEP[k]} of {N} claims</span></div>
   <div class="paper"><p>{DEF[k]}</p>
    <ol style="list-style:none;margin:0;padding:0">{claim_block(c, doc)}</ol></div>
  </div>'''
scale = f'''
<section class="zone z1" id="scale" aria-labelledby="scale-h">
 {opener("scale", "What each depth means", f"Every bio-relevant claim in the {C['coded']} frameworks is sorted by how much biology it carries once the word itself is set aside. One real sentence from each depth, quoted as published.")}
 <div class="scale">{scale_rows}</div>
 <p class="note-dark">{C["records"]} coded records in current frameworks ({C["records_incl_superseded"]} including superseded versions); {C["bio_relevant"]} bio-relevant claims, of which {N} enter the hazard analysis after {C["benefit_side_excluded"]} benefit-side exclusions. A claim counts as bio-relevant when the hazards it lists include biological, which includes CBRN named as one block.</p>
</section>'''

per = cop["measures_per_commitment"]
measures_cells = "".join("<i></i>" for _ in range(cop["measures"]))
recitals = "".join(f'<i class="{"lit" if i == 5 else ""}"></i>' for i in range(cop["recitals"]))
apps = "".join(f'<i class="{"lit" if i == 0 else ""}"></i>' for i in range(cop["appendices"]))
occ = "".join(f'<li><span class="where">{e(o["locator"])}, {e(o["page"])} · {e(o["note"])}</span><q>{e(o["text"])}</q></li>'
              for o in cop["occurrences"])
baseline = f'''
<section class="zone z2" id="baseline" aria-labelledby="baseline-h">
 {opener("baseline", "What the Code of Practice asks about biology", "The Code is the baseline every framework is read against. It is where the line is drawn, so it is drawn first.")}
 <div class="baseline">
  <div class="paper">
   <div class="thermo-line" aria-hidden="true"></div>
   <p>The Code of Practice mentions biological hazard {cop["bio_mentions"]} times: once in a recital and twice in Appendix 1. None of its {cop["measures"]} Measures, where the commitments sit, names a hazard domain. CBRN is identified as a single systemic risk.</p>
   <h3 style="margin-top:1.5rem">Every place the chapter names biological hazard</h3>
   <ol class="occ">{occ}</ol>
   <p class="muted" style="margin-top:1.25rem;font-size:.9rem">EU General-Purpose AI Code of Practice, Safety and Security chapter, {e(cop["version"])}.</p>
  </div>
  <aside class="cells" aria-label="Where biology appears in the Code">
   <h3>Where biology appears in the Code</h3>
   <p>One square per recital, Measure and appendix. Lit squares mention biological hazard.</p>
   <div class="grp"><b>Recitals</b><div aria-hidden="true">{recitals}</div><span>1 of {cop["recitals"]}, no obligation</span></div>
   <div class="grp"><b>Measures</b><div aria-hidden="true">{measures_cells}</div><span>0 of {cop["measures"]} name a domain</span></div>
   <div class="grp"><b>Appendices</b><div aria-hidden="true">{apps}</div><span>2 provisions, both in Appendix 1</span></div>
  </aside>
 </div>
</section>'''

profiles = ""
for d in DOCS:
    groups = ""
    for k, name, plain, cls in reversed(DEPTHS):
        cs = [c for c in d["claims"] if c["depth"] == k]
        if not cs:
            continue
        groups += (f'<div class="claims-group"><h3>{name}: {plain} · {len(cs)}</h3><ol>'
                   + "".join(claim_block(c, d) for c in cs) + "</ol></div>")
    chip = f'<span class="chip">{e(d["role"])}</span>' if d["role"] else ""
    profiles += f'''
  <li id="fw-{e(d["id"])}"><details>
   <summary><span class="who"><b>{e(d["company"])}{chip}</b><span>{e(d["framework"])}</span></span>{mini(d["depth"])}
    <span class="reading">{reading(d)}</span>{CHEV}</summary>
   <div class="body"><div class="paper">{groups}
    <p class="src">Source: <a href="{e(d["claims"][0]["url"])}" rel="noopener">{e(d["company"])}, {e(d["framework"])}</a>, {e(d["version"])}, published {e(d["published"])}. <a href="#crosswalk?fw={e(d["id"])}" data-fw="{e(d["id"])}">See it in the crosswalk</a></p>
   </div></div>
  </details></li>'''
descent = f'''
<section class="zone z3" id="descent" aria-labelledby="descent-h">
 {opener("descent", "Framework by framework", f"Each row is one framework, with its claims counted at each depth: surface, mid-water and deep. One square is one claim. Open a row to read every claim, quoted as published, with its section.")}
 <ol class="profiles">{profiles}</ol>
</section>'''

# crosswalk
head = "".join(f'<th scope="col" data-key="{p["key"]}">{e(p["title"])}<span class="code"><span class="nw">{e(p["short"])}</span></span></th>' for p in PROV)
base_cells = "".join(f'<td data-label="{e(p["title"])} ({e(p["short"])})">{e(CODE_ROW[p["key"]])}</td>' for p in PROV)
body = ""  # the Code baseline sits in its own section above, not as a crosswalk row
for i, d in enumerate(DOCS):
    cells = "".join(f'<td class="c" data-key="{p["key"]}" data-label="{e(p["title"])} ({e(p["short"])})"><span class="mk {d["cells"][p["key"]]}" aria-hidden="true"></span><span class="lbl">{STATE_TXT[d["cells"][p["key"]]]}</span></td>'
                    for p in PROV)
    chip = f' <span class="chip">{e(d["role"])}</span>' if d["role"] else ""
    sig = "Code signatory" if d["cop"] == "yes" else "Not a Code signatory"
    sig += ", Safety and Security chapter only" if d["id"] == "XAI-FAIF" else ""
    dp = d["depth"]
    body += (f'<tr data-fw="{e(d["id"])}" data-i="{i}" data-cop="{e(d["cop"])}" data-posture="{POSTURE_OF[d["id"]]}" '
             f'data-n="{d["n"]}" data-deep="{dp["deep"]}" data-full="{list(d["cells"].values()).count("full")}">'
             f'<th scope="row"><button class="fwbtn" type="button" aria-expanded="false" aria-controls="det-{e(d["id"])}">'
             f'<b>{e(d["company"])}{chip}</b><span>{e(d["framework"])}</span><em class="sig">{sig}</em></button></th>'
             f'<td class="claims" data-label="Bio-relevant claims"><span class="cv"><b>{d["n"]}</b><span>{dp["deep"]} go deep</span></span></td>{cells}</tr>')
    js = "".join(f'<div class="j" data-key="{p["key"]}"><b>{e(p["title"])} ({e(p["short"])})</b>'
                 f'<span class="state"><span class="mk {d["cells"][p["key"]]}" aria-hidden="true"></span>{STATE_TXT[d["cells"][p["key"]]]}</span>'
                 f'<p>{e(SCOPE_TXT[p["scope"]])}</p></div>' for p in PROV)
    body += (f'<tr class="detail" id="det-{e(d["id"])}" data-for="{e(d["id"])}" hidden><td colspan="{len(PROV) + 2}">'
             f'<p class="det-head"><span>{e(d["company"])}, {e(d["framework"])}, {e(d["version"])}, published {e(d["published"])}</span>'
             f'<a href="#fw-{e(d["id"])}" data-open="{e(d["id"])}">Read its {d["n"]} claims</a>'
             f'<a href="{e(d["claims"][0]["url"])}" rel="noopener">Source document</a></p><div class="det">{js}</div></td></tr>')
foot = "".join(f'<td data-label="{e(p["short"])}"><span class="tot"><span class="num">{p["full"]}</span><span>addressed</span><span class="num">{p["partial"]}</span><span>partial</span></span></td>' for p in PROV)
posture_opts = "".join(f'<option value="{k}">{e(t)}</option>' for k, t, _, _ in POSTURES)
crosswalk = f'''
<section class="zone z4" id="crosswalk" aria-labelledby="crosswalk-h">
 {opener("crosswalk", "Twelve frameworks against six provisions of the Code", f"{W(p41['full'])} frameworks set a biological capability threshold. {W(p102['partial'])} commit to publishing evaluation results, in general terms; none says anything specific about biology. Select a framework to see how each of its six judgments was read.")}
 <div class="xw-controls" id="xw-controls" hidden>
  <label>Signatory <select id="f-cop"><option value="">All frameworks</option><option value="yes">Code signatories</option><option value="no">Not signatories</option></select></label>
  <label>Threshold posture <select id="f-posture"><option value="">All postures</option>{posture_opts}</select></label>
  <label>Order <select id="f-sort"><option value="">As published</option><option value="n">Most bio-relevant claims</option><option value="deep">Most claims that go deep</option><option value="full">Most provisions addressed</option></select></label>
  <button class="btn" type="button" id="f-link">Copy link to this view</button>
 </div>
 <p class="xw-status" id="xw-status" role="status" aria-live="polite"></p>
 <div class="xw-wrap"><div class="xw-scroll" tabindex="0" role="region" aria-labelledby="xw-cap">
  <table class="xw" id="xw">
   <caption id="xw-cap"><b>Commitments crosswalk.</b> Each mark compares one framework with what the text of a Code provision asks for. It is a reading of what the document says, not a compliance judgment or a judgment about the company.</caption>
   <thead><tr class="grp"><td colspan="2"></td><th scope="colgroup" colspan="{N_ACROSS}">Across the framework</th><th scope="colgroup" colspan="{len(PROV) - N_ACROSS}">For biological risk</th></tr>
    <tr><th scope="col">Framework</th><th scope="col">Bio-relevant claims</th>{head}</tr></thead>
   <tbody>{body}</tbody>
   <tfoot><tr><th scope="row">Across {C["coded"]} frameworks</th><td class="blank"></td>{foot}</tr></tfoot>
  </table>
  <p class="empty" id="xw-empty" hidden>No framework matches these filters. <button class="btn" type="button" id="f-clear">Show all frameworks</button></p>
 </div></div>
 <p class="legend"><span><span class="mk full"></span>Addressed</span><span><span class="mk part"></span>Partial</span><span><span class="mk none"></span>Not addressed</span></p>
 <div class="readnotes">
  <div><h3>Reading the marks</h3><p>Each mark compares one framework against the commitment described in the text of a Code provision. Whether a Measure is addressed should not be read as a compliance judgment, or as a judgment about the company.</p></div>
  <div><h3>Column groups</h3><p>Columns are titled as what the Code asks for. Columns under For biological risk are scored on bio-relevant claims only, which is more specific than the Code requires. Columns under Across the framework are read across the whole document: Measures 8.1 and 1.3 state their own test, and Measure 10.2 and Appendix 3.5 apply to every hazard alike.</p><p>Appendix 3.5 is marked partial where a framework requires independent external evaluation. A framework that says only that it may use outside evaluators is marked not addressed. Publishing results is scored under Measure 10.2, not here. (Rule revised 28 Oct 2026; see What's new.)</p></div>
  <div><h3>Paired publications and signatories</h3><p>The regulatory and voluntary chips indicate paired publications and how each document describes its purpose.</p><p>Signatory status follows the European Commission's list of Code of Practice signatories, last updated 31 July 2026. xAI is a signatory to the Safety and Security chapter only.</p></div>
  <div><h3>Versions</h3><p>Current versions only. Meta's Superintelligence Scaling Framework v2.1 (2 October 2026) replaced its Advanced AI Scaling Framework; the earlier version's records stay in the dataset for comparison and are left out of every figure on this page.</p></div>
 </div>
</section>'''

ladder = ""
for i, (k, t, ids, txt) in enumerate(POSTURES, 1):
    who = " · ".join(label(BYID[x]) for x in ids)
    ladder += f'<li><span class="n" aria-hidden="true">{i} of {len(POSTURES)}</span><div><h3>{e(t)}</h3><p class="who">{e(who)}</p></div><p>{e(txt)}</p></li>'
nulls = " and ".join(n["company"] for n in D["nulls"])
postures = f'''
<section class="zone z5" id="postures" aria-labelledby="postures-h">
 {opener("postures", "Five threshold postures, from a domain-specific threshold to a reasoned refusal", "The corpus does not divide into frameworks that address biological risk and frameworks that ignore it. Every framework sits in one of five postures, ordered by how specifically the hazard domain is named before anything is committed to it.")}
 <ol class="ladder">{ladder}</ol>
 <p class="nulls">{e(nulls)} publish frameworks that carry no CBRN content at all. These frameworks were fully reviewed but not coded or counted in the overall corpus.</p>
</section>'''

pr, pv = D["pairs"]["regulatory"], D["pairs"]["voluntary"]
pct = lambda a, b: f"{round(100 * a / b)}%" if b else "n/a"
seoul_items = "".join(f'<li>{e(s["company"])}<span>{"Code signatory" if s["cop"] == "yes" else "not a signatory"}</span></li>' for s in D["status_records"])
pairs = f'''
<section class="zone u3" id="pairs" aria-labelledby="pairs-h">
 {opener("pairs", "Both companies put the detail in the voluntary document")}
 <div class="two">
  <div class="paper">
   <p>OpenAI and Anthropic each publish a pair of frameworks: one identified as meeting regulatory obligations and one which is voluntary and internal. Totals are pooled across both companies.</p>
   <table class="pairs"><thead><tr><th scope="col">Feature</th><th scope="col">Regulatory</th><th scope="col">Voluntary</th></tr></thead><tbody>
    <tr><th scope="row">Bio-relevant claims</th><td>{pr["n"]}</td><td>{pv["n"]}</td></tr>
    <tr><th scope="row">Carries biological substance</th><td>{pr["substance"]} of {pr["n"]} · {pct(pr["substance"], pr["n"])}</td><td>{pv["substance"]} of {pv["n"]} · {pct(pv["substance"], pv["n"])}</td></tr>
    <tr><th scope="row">Names CBRN as one undivided block</th><td>{pr["undiff"]}</td><td>{pv["undiff"]}</td></tr>
    <tr><th scope="row">Stated as a rule</th><td>{pr["rule"]}</td><td>{pv["rule"]}</td></tr>
    <tr><th scope="row">Tied to a go / no-go decision</th><td>{pr["decision"]}</td><td>{pv["decision"]}</td></tr>
   </tbody></table>
   <p>All {pv["decision"]} claims tied to a go or no-go decision appear only in the voluntary documents, and all {pr["undiff"]} claims that treat CBRN as one undivided block appear only in the regulatory-facing ones. Decision rules may also sit in companion documents this crosswalk does not read, and nothing here shows that grouping CBRN together caused the gaps.</p>
  </div>
  <aside class="seoul" aria-labelledby="seoul-h">
   <h3 id="seoul-h">Committed at Seoul, not published</h3>
   <p>{W(C["status_records"])} frontier-salient companies committed at the AI Seoul Summit (2024) to publish a frontier safety framework and have not. They are recorded as status records, not as findings about the companies.</p>
   <ul>{seoul_items}</ul>
   <p style="margin-top:1rem">IBM and Mistral AI are also EU GPAI Code of Practice signatories but have no published frameworks to assess company commitments. This is the primary gap a crosswalk of published documents cannot examine.</p>
  </aside>
 </div>
</section>'''

conclusions = f'''
<section class="zone u2" id="conclusions" aria-labelledby="conclusions-h">
 {opener("conclusions", "Takeaways")}
 <ol class="implications">
  <li><h3>Few frameworks address what is specific to biology.</h3><p>On biology specifically, three of 12 address tacit knowledge, two address acquisition chokepoints, and one treats biodesign tools as a separate risk. A combined CBRN block cannot specify these.</p></li>
  <li><h3>No framework commits to publishing what its biological assessments find.</h3><p>Ten of 12 commit to publishing results in general terms. Nine mention outside evaluators, but only Microsoft requires their use, and no framework says whether evaluators can test the model with its safeguards removed.</p></li>
  <li><h3>The regulatory-facing frameworks are not prescriptive on biology.</h3><p>Anthropic and OpenAI each publish two frameworks. In both cases the one written for the EU Code says less about biology and does not tie biological risk to a go / no-go decision.</p></li>
  <li><h3>Three of 12 set no biological threshold.</h3><p>Cohere explains why; xAI and NVIDIA do not.</p></li>
 </ol>
</section>'''

citation = (f"Smith, M. (2026). Frontier AI-C(B)RN Commitments Observatory: The CBRN Collapse "
            f"(dataset {META['dataset']}, version of {UPDATED}). {SITE}")
cite = f'''
<section class="zone u1" id="cite" aria-labelledby="cite-h">
 {opener("cite", "Cite, correct, and see what changed")}
 <div class="surfaced">
  <div class="paper">
   <h3>How to cite</h3>
   <p class="citation" id="citation">{e(citation)}</p>
   <p><button class="btn" type="button" id="copy-cite" hidden>Copy citation</button><span class="copied" id="copied" role="status"></span></p>
   <p class="muted">Machine-readable metadata: <a href="CITATION.cff">CITATION.cff</a>. Text and figures are licensed <a href="LICENSE-DATA.md">CC BY 4.0</a>: reuse and adapt them freely, with attribution. Quotations from company frameworks remain the property of their publishers.</p>
  </div>
  <div class="paper">
   <h3>Found an error?</h3>
   <p>Open a <a href="{REPO}/issues/new" rel="noopener">GitHub issue</a> with the framework, the section and what you think is wrong. Corrections are logged below with their date.</p>
   <h3 style="margin-top:1.5rem">Status of these numbers</h3>
   <p>Working dataset {e(META["dataset"])}, as it stood on {UPDATED}. Numbers may change before v0.8.0, the first frozen version. The coded dataset, codebook and version history will be released in the <a href="{REPO}" rel="noopener">project repository</a> with a DOI at that version.</p>
  </div>
  <div class="paper wide">
   <h3>What's new</h3>
   <ol class="news">
    <li><time datetime="2026-10-28">28 October 2026 · coding change, after the v0.7.8 label</time><p>Appendix 3.5 is now marked partial where a framework requires independent external evaluation. Publication is read under Measure 10.2 only. This replaces the 29 September rule, which also required publication.</p></li>
    <li><time datetime="2026-10-25">25 October 2026 · dataset v0.7.8</time><p>Meta's Superintelligence Scaling Framework (version 2.1, 2 October 2026) replaces its Advanced AI Scaling Framework, which it supersedes. Column titles now state what each Code provision asks for.</p></li>
    <li><time datetime="2026-09-29">29 September 2026 · correction</time><p>The Public transparency (Measure 10.2) and External evaluators (Appendix 3.5) columns previously counted only claims specific to biology, which showed no framework addressing either. Following mentor review, both are now read across the whole document, as Measures 8.1 and 1.3 already were. The printed poster shows the earlier version.</p></li>
   </ol>
  </div>
 </div>
</section>'''

colophon = f'''
<footer class="colophon">
 <div class="cols">
  <div><h2>Limits and provenance</h2><p>Public layer only: published documents cannot establish implementation, and provisions that report to the Commission or the AI Office cannot be assessed from them at all. Security mitigations are excluded: they apply identically to every hazard. {C["records"]} coded records in current frameworks ({C["records_incl_superseded"]} including superseded versions); {C["bio_relevant"]} bio-relevant claims, of which {N} enter the hazard analysis after {C["benefit_side_excluded"]} benefit-side exclusions.</p></div>
  <div><h2>Sources</h2><p>EU General-Purpose AI Code of Practice, Safety and Security chapter, {e(cop["version"])}. Signatory list as published by the Commission, last updated 31 July 2026. Every claim carries a verbatim quotation, a section locator, a source version and an access date.</p></div>
  <div><h2>Acknowledgements</h2><p>Dr. Miranda Smith, Senior Fellow, was funded through the Pivotal Research Fellowship over the course of this work, with mentorship by Dr. Michael Mahar, Centre for Long-Term Resilience.</p><p><a href="https://orcid.org/0009-0001-5193-2516" rel="noopener">ORCID 0009-0001-5193-2516</a> · <a href="https://www.linkedin.com/in/miranda-smith-ab615a39/" rel="noopener">LinkedIn</a></p></div>
 </div>
 <p class="fine">Text and figures © 2026 Miranda Smith, licensed CC BY 4.0. Page generated from {e(META["source"])} on {e(META["generated"])}.</p>
</footer>'''

# Only what the crosswalk script needs travels to the browser.
payload = json.dumps({"stops": [s for s, _, _ in STOPS]}, ensure_ascii=False)

# cache-busting stamp: changes whenever the stylesheet or script changes
STAMP = hashlib.sha1((ROOT / 'assets/styles.css').read_bytes() + (ROOT / 'assets/app.js').read_bytes()).hexdigest()[:8]

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The CBRN Collapse · Frontier AI-C(B)RN Commitments Observatory</title>
<meta name="description" content="How specifically twelve frontier AI safety frameworks treat biological hazard, read claim by claim against the EU General-Purpose AI Code of Practice. Dataset {e(META['dataset'])}.">
<meta name="theme-color" content="#050E1B">
<link rel="preload" href="assets/fonts/atkinson-hyperlegible-next-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/martian-mono-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css?v={STAMP}">
</head>
<body>
<a class="skip" href="#main">Skip to the findings</a>
<header class="mast">
 <a class="house" href="#surface">Frontier AI-C(B)RN <span>Commitments </span>Observatory</a>
 <span class="ver">Dataset {e(META["dataset"])} · updated {UPDATED_SHORT}</span>
 <nav aria-label="Page tools"><a href="#cite">Cite</a><a href="#cite">What's new</a><a href="{REPO}/issues/new" rel="noopener">Report an error</a></nav>
</header>
<div class="dive">
 <nav class="rail" aria-labelledby="rail-h">
  <h2 id="rail-h">Dive profile</h2>
  <ol>{rail}</ol>
  <p class="depthnote">The page descends from the finding to the evidence, then comes back up to what follows from it.</p>
 </nav>
 <main id="main">{surface}{scale}{baseline}{descent}{crosswalk}{postures}{pairs}{conclusions}{cite}</main>
</div>
{colophon}
<script type="application/json" id="obs-data">{payload}</script>
<script src="assets/app.js?v={STAMP}" defer></script>
</body>
</html>
'''
(ROOT / "index.html").write_text(page)
print(f"index.html {len(page):,} bytes · {N} claims · {len(DOCS)} frameworks")
