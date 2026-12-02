# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Static HTML/CSS (plain HTML, CSS and JS, no framework). Served by GitHub Pages from github.com/MirandaS88/CBRN-Observatory at mirandas88.github.io/CBRN-Observatory. The current page is a single `index.html`.

## Users

All three audiences are primary:

- **Policy researchers** comparing what frontier AI companies commit to on CBRN, and on biology in particular, and wanting claim-level evidence they can check and reuse.
- **Policymakers and their staff** (EU AI Office, government, treaty and Code of Practice discussions) who need quick, citable findings for briefs and consultations.
- **A mixed public audience**: journalists, academics and interested readers browsing the findings.

## Product Purpose

The Frontier AI-C(B)RN Commitments Observatory is a public record of what frontier AI companies commit to on chemical, biological, radiological and nuclear (CBRN) risk, with an initial focus on biology. It reads each company's published safety framework claim by claim, codes every claim to one codebook, and compares the frameworks against the EU General-Purpose AI Code of Practice (Safety and Security chapter). The research question: do company frameworks commit to more on biology than the Code requires, or do they match its minimum?

Success over the next few months:

- Findings are cited in policy briefs, consultations and Code of Practice discussions.
- Researchers download and reuse the dataset and codebook once they are released with a DOI at v0.8.0.
- The page stands as the public output of the Pivotal Research Fellowship.

## Positioning

A claim-level, single-codebook reading of every published frontier AI safety framework, read against a named regulatory baseline (the Code of Practice), with the verbatim source behind every coding, documented nulls and status records for companies that published nothing, and a public corrections log. It describes what documents say, never whether a company complies.

## Operating Context

- Readers move between the page, the source framework PDFs and their own briefs; findings need to be quotable with exact counts.
- The web page is one output alongside a printed poster and a presentation; the poster shows an earlier version of two columns (see the corrections log in README.md).
- Corrections arrive as GitHub issues naming the framework, section and suspected error.
- The coded dataset is versioned. The README states working dataset v0.7.6; internal work has reached v0.7.8. Numbers on the page may change before the v0.8.0 freeze.

## Capabilities and Constraints

- Corpus: twelve coded frameworks from ten companies (Amazon, Anthropic x2, Cohere, G42, Google DeepMind, Meta, Microsoft, NVIDIA, OpenAI x2, xAI). Samsung Electronics and NAVER are documented nulls (no CBRN content). Six AI Seoul Summit (2024) signatories that never published a framework are status records.
- Layers are document types: Layer 1 frameworks (coded), Layer 2 system and model cards (pilot), Layer 3 informal statements (planned).
- Published, publicly accessible documents only. They cannot demonstrate implementation; private reporting to the EU AI Office or evaluators is not visible.
- Framework-wide infrastructure (security posture, incident response, legal machinery) is out of scope unless conditioned on a hazard- or capability-specific trigger.
- Terminology: "addressed / partially addressed / not addressed" is a reading of what a document says, not a compliance judgment or a judgment about the company. Absence of a document is a status record, never framed as negligence.
- Licences: CC BY 4.0 for dataset, codebook, web page and documentation; MIT for scripts. Verbatim quotations remain their publishers' property and are covered by neither licence.
- Undecided: what the v0.8.0 release adds to the site (dataset downloads, codebook, coder tools) and how it is presented.

## Brand Commitments

- Name: Frontier AI-C(B)RN Commitments Observatory. The current page is titled "The CBRN Collapse".
- Voice: direct, skeptical, no overclaiming. Give exact counts ("28 of 67"), not "most", unless it is a majority. No em dashes or en dashes. Never use the verb "bite" for rules.
- Author attribution: Dr. Miranda Smith, Senior Fellow, funded through the Pivotal Research Fellowship, mentored by Dr. Michael Mahar, Centre for Long-Term Resilience. ORCID 0009-0001-5193-2516.

## Evidence on Hand

- `index.html`: the live crosswalk page (headline findings, threshold groupings, provision comparison).
- `README.md`: headline findings, scope and limits, corrections log, contact routes.
- `CITATION.cff`: citation metadata; DOI to follow at v0.8.0.
- Headline findings (current page): 52 of 67 bio-relevant claims name biology without saying anything specific about it; 28 of 67 treat the four CBRN domains as one block; nine of twelve frameworks set a biological capability threshold; ten of twelve commit to publishing evaluation results in general terms, none specific to biology.
- In the wider Observatory folder: master dataset, codebook, coverage matrices, source PDFs, poster and presentation files.
- Absent, and not to be fabricated: testimonials, endorsements, usage or citation counts, press coverage, a DOI (until v0.8.0), and any claim about company compliance or implementation.

## Product Principles

1. **Every number is checkable.** Counts trace to coded claims, and claims trace to verbatim source text.
2. **Describe documents, not companies.** Coverage marks say what a framework states; they never judge compliance or intent.
3. **Precision over impact.** Exact counts and stated limits beat a punchier claim the data cannot carry.
4. **Corrections are public.** Errors are invited, logged and dated, not quietly fixed.
5. **Versioned and citable.** Readers always know which dataset version they are looking at and how to cite it.

## Accessibility & Inclusion

WCAG 2.2 AA. Policy and public-sector readers may rely on assistive technology, so tables, charts and coverage marks need text equivalents and must not depend on colour alone.
