# Frontier AI-C(B)RN Commitments Observatory

A public record of what frontier AI companies commit to on chemical, biological, radiological and nuclear (CBRN) risks, with an initial focus on the biological domain, specifically.

The Observatory reads each company's published safety framework claim by claim and codes every claim to one codebook. The current crosswalk compares twelve frameworks from ten companies against the EU General-Purpose AI Code of Practice (Safety and Security chapter), and asks: do company frameworks commit to more on biology than the Code requires, or do they match its minimum?

**Web version:** [mirandas88.github.io/CBRN-Observatory](https://mirandas88.github.io/CBRN-Observatory/)

## Status

Draft for user testing (December 2026). Company, model and framework names are hidden on the web version for this round, and the data is still under review. Current framework versions only. The coded dataset, codebook and version history will be released here with a DOI at v0.8.0, the first frozen version.

## What is in this repository

| Path | What it is |
|---|---|
| `index.html` and the other `.html` pages | The web version, served at the address above (draft for user testing, names hidden) |
| `site_data.js` | The data the pages read, built from the master dataset with names replaced |
| `assets/fonts/` | Fonts for the dark version of the pages |
| `archive-outdated/` | Coder reference tools for codebook v0.5.x. Outdated: kept for the record, not for use |

The dataset, codebook, scripts and coder tools aligned with the current codebook are added at v0.8.0.

## Scope and limits

- Published and publicly-accessible documents only. These cannot demonstrate implementation. Any information a company reports privately to the EU AI Office or to evaluators is not visible.
- Twelve frameworks are coded. Two further companies publish frameworks that carry no CBRN content; they were reviewed and recorded as documented nulls. Six companies that committed at the AI Seoul Summit (2024) to publish a framework have not, and are recorded as status records.
- Framework-wide infrastructure (security posture, incident response operations, legal and compliance machinery) is out of scope unless a measure is conditioned on a hazard-specific or capability-specific trigger. Measures that apply identically to every hazard by construction carry no signal about whether biological risk receives differentiated treatment, which is the research question.

## Licence

- Dataset, codebook, web page and documentation: [CC BY 4.0](LICENSE-DATA.md). Reuse and adapt them freely, with attribution.
- Scripts: [MIT](LICENSE).
- Verbatim quotations from company frameworks remain the property of their publishers and are reproduced for research and commentary. Neither licence covers them.

## Citing

Use the "Cite this repository" button on GitHub, or see [`CITATION.cff`](CITATION.cff). A DOI will be added at v0.8.0.

## Corrections log

- **29 September 2026.** The Public transparency (Measure 10.2) and External evaluators (Appendix 3.5) columns previously counted only claims specific to biology, which showed no framework addressing either. Following mentor review, both are now read across the whole document, as Measures 8.1 and 1.3 already were. The printed poster shows the earlier version.

- **28 October 2026.** External evaluators (Appendix 3.5) is now scored on what Appendix 3.5 asks: partial where a framework requires independent external evaluation, not addressed where it says only that it may use outside evaluators. The earlier rule also required a commitment to publish the evaluation, a condition that sits outside Appendix 3.5 and is already scored under Measure 10.2. One framework moves to partial and another to not addressed. No coded record changed.

- **1 November 2026.** Page rebuilt from dataset v0.7.8: one company's updated framework replaces its earlier version, figures updated (69 bio-relevant claims in current frameworks), and the crosswalk columns are retitled as what the Code asks for and grouped "Across the framework" and "For biological risk".

- **2 December 2026.** Page redesigned and rebuilt from dataset v0.7.8 as it stood on 2 December 2026. Figures change with coding since 1 November: 70 bio-relevant claims enter the hazard analysis (was 69), 55 carry no biology beyond the word itself (was 54), 30 name all four hazard domains as one undivided block (was 28) and 4 give a reason for treating biological hazard differently (was 3). One framework now carries 16 bio-relevant claims (was 15). The crosswalk judgments are unchanged. The page now quotes every bio-relevant claim with its section locator, gives a citation dated to the build, and is generated from the master dataset by `data/build_data.py` and `data/build_page.py`.

- **7 December 2026.** The web version is replaced by a draft for user testing, with company, model and framework names hidden. It adds a landing page and views of identified good practice on biological risk alongside the EU Code crosswalk. The previous named page and its data file are taken off the site until testing ends.

- **18 December 2026.** Corrections after user-testing feedback. (1) "Commits to an action when a threshold is crossed" showed "Bio" for three frameworks whose thresholds cover CBRN as a block; the site build counted CBRN-block claims as biology-specific. They now show "CBRN", matching the coded data. (2) One framework's "Reports incidents to authorities" assessment rested on a table of safeguards that could be used, not a commitment; it is now "Not stated". (3) "Says whether a threshold can be set aside" is retitled "Says whether commitments can be relaxed or set aside", since the routes recorded include lowering safeguards as well as setting thresholds aside. (4) "Says who decides and who reviews" is under review: for some documents the site picked up the wrong passages. No other coded record changed.

## Corrections and contact

Found an error in a coding or a quotation? Please open a [GitHub issue](https://github.com/MirandaS88/CBRN-Observatory/issues) with the framework, the section and what you think is wrong. For anything else: [LinkedIn](https://www.linkedin.com/in/miranda-smith-ab615a39/). ORCID: [0009-0001-5193-2516](https://orcid.org/0009-0001-5193-2516).

## Acknowledgements

Dr. Miranda Smith, Senior Fellow, was funded through the Pivotal Research Fellowship over the course of this work, with mentorship by Dr. Michael Mahar, Centre for Long-Term Resilience.
