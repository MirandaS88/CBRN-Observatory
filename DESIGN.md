---
name: Frontier AI-C(B)RN Commitments Observatory
description: A claim-level crosswalk of frontier AI safety frameworks on biology, read as a dive from surface to depth and back.
colors:
  water-surface: "#173A57"
  water-1: "#12304A"
  water-2: "#0E263D"
  water-3: "#0A1C30"
  water-4: "#071425"
  water-abyss: "#050E1B"
  water-rule: "#2B4663"
  water-rule-dim: "#1E3550"
  water-rule-dash: "#3A5878"
  snow: "#F2F5F8"
  chalk: "#C3D0DC"
  chalk-dim: "#9FB2C4"
  thermocline: "#23D6E6"
  paper: "#F1F5F8"
  paper-shade: "#E3EAF0"
  paper-rule: "#C5D1DB"
  ink: "#0A1626"
  ink-2: "#38485C"
  ink-3: "#56677A"
  mark-open: "#5B6B7D"
typography:
  display:
    fontFamily: "Atkinson Hyperlegible Next, system-ui, sans-serif"
    fontSize: "clamp(2.6rem, 4.6vw, 4rem)"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Atkinson Hyperlegible Next, system-ui, sans-serif"
    fontSize: "clamp(1.7rem, 2.6vw, 2.35rem)"
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: "-0.015em"
  title:
    fontFamily: "Atkinson Hyperlegible Next, system-ui, sans-serif"
    fontSize: "1.2rem"
    fontWeight: 700
    lineHeight: 1.25
  gloss:
    fontFamily: "Atkinson Hyperlegible Next, system-ui, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 600
    lineHeight: 1.4
  body:
    fontFamily: "Atkinson Hyperlegible Next, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
    fontFeature: "tnum"
  lede:
    fontFamily: "Atkinson Hyperlegible Next, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.6
  small:
    fontFamily: "Atkinson Hyperlegible Next, system-ui, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 400
    lineHeight: 1.5
  caption:
    fontFamily: "Atkinson Hyperlegible Next, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.45
  count:
    fontFamily: "Martian Mono, ui-monospace, Menlo, monospace"
    fontSize: "1.35rem"
    fontWeight: 500
    lineHeight: 1
    letterSpacing: "-0.03em"
  label:
    fontFamily: "Martian Mono, ui-monospace, Menlo, monospace"
    fontSize: "0.78rem"
    fontWeight: 500
    lineHeight: 1.2
rounded:
  hairline: "1px"
  sm: "2px"
  md: "3px"
  full: "50%"
spacing:
  gutter: "clamp(1.25rem, 4vw, 4rem)"
  zone-top: "4.5rem"
  zone-bottom: "5rem"
  panel: "clamp(1.5rem, 3vw, 2.75rem)"
  rail: "17rem"
  measure: "35rem"
  content: "72rem"
  crosswalk: "84rem"
components:
  paper-panel:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "{spacing.panel}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.snow}"
    rounded: "{rounded.md}"
    padding: "0.45rem 0.9rem"
    height: "2.5rem"
  button-ghost-paper:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "0.45rem 0.9rem"
    height: "2.5rem"
  button-ghost-paper-hover:
    backgroundColor: "{colors.paper-shade}"
  select:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "0.45rem 2rem 0.45rem 0.65rem"
    height: "2.5rem"
  chip:
    backgroundColor: "transparent"
    textColor: "{colors.chalk}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "0.12rem 0.5rem"
  masthead:
    backgroundColor: "{colors.water-abyss}"
    textColor: "{colors.snow}"
    height: "3.5rem"
    padding: "0 1.5rem"
---

# Design System: Frontier AI-C(B)RN Commitments Observatory

## Overview

**Creative North Star: "Specificity Depth"**

The page is a dive. Its frame is water that darkens section by section as the reader descends from the headline finding to the full crosswalk, then lightens again on the ascent through conclusions to the citation. Depth is the data's own metaphor: a claim that only says the word "biological" stays at the surface, a bare biological noun reaches mid-water, a claim that names an agent, benchmark or method goes deep. One cyan line, the thermocline, marks the EU Code of Practice baseline and nothing else.

Reading happens on paper. Every verbatim quote, finding and table sits on a light, cool paper panel floating in the water, so long text is read dark on light while the frame carries orientation, section names and summary counts in chalk on ink blue. Density is high but paced: each depth is explained in plain words before it is shown. Counts, claim IDs and depth labels are set in a monospace so every number reads as a checkable record.

The system rejects the think-tank data page: no navy callout boxes, no stat tiles, no single dense matrix at the top.

**Key Characteristics:**
- A six-step water ramp that deepens per section, then rises through the same steps on the way up.
- Light paper panels for all reading; the dark frame is for orientation only.
- Cyan used once, as the Code of Practice baseline.
- Atkinson Hyperlegible Next for prose; Martian Mono for counts, claim IDs and depth labels.
- Two mark vocabularies that never mix: squares for depth, circles for coverage judgments.
- A left dive-profile rail as the table of contents, becoming a sideways depth bar on phones.

## Colors

Cool, desaturated ink blues stepped by depth, chalk and snow for text on the frame, a pale cool paper for reading, and one saturated cyan held in reserve.

### Primary
- **Thermocline Cyan** (#23D6E6): the Code of Practice baseline only. It appears as the 3px thermocline line in the Thermocline section and as lit cells in the "where biology appears in the Code" map. Never used for links, focus, hover or emphasis.

### Neutral (frame: the water)
- **Surface Water** (#173A57): the first section (Surface).
- **Water 1 to 4** (#12304A, #0E263D, #0A1C30, #071425): successive descent sections (The scale, Thermocline, Descent, The wall), reused in reverse for the ascent (Two documents on water 3, Ascent on water 2, Surfaced and the colophon on water 1).
- **Abyss** (#050E1B): the deepest section (Turnaround), the page body, the rail and the masthead (at 94% opacity with blur).
- **Water Rule** (#2B4663): hairlines on the frame: list dividers, panel outlines on dark, the rail spine, the right half of the depth line. **Dim Water Rule** (#1E3550) separates masthead and rail from content; **Dashed Water Rule** (#3A5878) divides bands inside the depth gauge.
- **Snow** (#F2F5F8): headings and primary text on the frame; filled depth squares; focus ring on dark.
- **Chalk** (#C3D0DC): secondary text, ledes and depth labels on the frame.
- **Dim Chalk** (#9FB2C4): tertiary notes and captions on the frame; outlines of hollow marks on dark.

### Neutral (reading: the paper)
- **Paper** (#F1F5F8): reading panels, crosswalk table, select fields.
- **Paper Shade** (#E3EAF0): table heads and foots, citation block, hover on paper buttons.
- **Paper Rule** (#C5D1DB): all hairlines on paper.
- **Ink** (#0A1626): text and filled marks on paper; quote rule.
- **Ink 2** (#38485C) and **Ink 3** (#56677A): secondary and tertiary text on paper (cite lines, small units).
- **Open Mark Grey** (#5B6B7D): outline of "not addressed" circles and surface squares on paper.

### Named Rules
**The Thermocline Rule.** Cyan means the Code of Practice baseline and nothing else. If an element is not the Code, it is not cyan; the reader should be able to find the baseline anywhere on the page by colour alone, and never be misled by it.

**The Water Order Rule.** Section backgrounds follow the dive: water 0 to 5 on the descent, then 3, 2, 1 on the ascent. A new section takes the step its position in the story implies; it never jumps out of order or introduces a new hue.

## Typography

**Body Font:** Atkinson Hyperlegible Next (with system-ui, sans-serif), self-hosted variable 200 to 800 with italic.
**Label/Mono Font:** Martian Mono (with ui-monospace, Menlo, monospace), self-hosted variable 100 to 800.

**Character:** A legibility-first humanist grotesque carries every sentence, plainly and at a generous size; a wide, technical mono carries every number and reference so data reads as record rather than rhetoric. Tabular figures are on globally.

### Hierarchy
Every size on the page is one of these steps; there are no in-between sizes.
- **Display** (700, clamp(2.6rem, 4.6vw, 4rem), line-height 1, -0.03em): the page title only, on paper in the Surface section.
- **Headline** (700, clamp(1.7rem, 2.6vw, 2.35rem), 1.12, -0.015em, max 30ch, balanced): one per section opener, on the frame.
- **Title** (700, 1.0625 to 1.2rem, 1.25 to 1.3): panel and list headings (h3). Takeaways use a larger title, clamp(1.35rem, 2vw, 1.7rem).
- **Gloss** (600, 1.25rem, 1.4): the one-line plain gloss under the title.
- **Lede** (400, 1.125rem, 1.6): section ledes, in Chalk on the frame.
- **Body** (400, 1.0625rem, 1.6): all prose. Paper text is capped at a 35rem measure.
- **Small** (400, 0.95rem): secondary prose, notes on the frame, table cells, controls.
- **Caption** (400, 0.875rem): captions, meta lines, citation lines, legends, rail subtitles.
- **Count** (Martian Mono 500, 1.25 to 1.35rem, -0.03em): headline counts ("55 of 70") and band totals.
- **Label** (Martian Mono 500, 0.78rem): depth labels, rail stop names, claim IDs, Code references, dates, chip text, claims-group headings. Sentence case, never uppercase.

### Named Rules
**The Record Rule.** Any count, claim ID, section reference, version number or date is set in Martian Mono. Prose never carries a number in the sans when the number is the point.

**The Label Below Rule.** A section's depth label sits on a rule beneath its heading, not above it. Nothing is stacked over an h2.

## Layout

A two-column dive on desktop: a 17rem sticky rail on the left (below a 3.5rem sticky masthead) and a main column of full-bleed water sections. Each section pads 4.5rem top, 5rem bottom, with side gutters of clamp(1.25rem, 4vw, 4rem). Content inside a section is capped at 72rem (the crosswalk at 84rem); paper prose at 35rem. The Surface section pairs the paper reading panel (1.15fr) with the depth gauge (0.85fr). Recurring two-part rows use a fixed key column beside a flexible paper panel (the scale rows at 13rem, implications at 22rem, postures as a number, title, reading ladder).

Breakpoints: at 1100px all paired grids collapse to one column and framework profile summaries reflow. At 860px the rail becomes a sticky horizontal depth bar under the masthead (stop names only, scrolling sideways, current stop kept in view), the masthead version label hides, and key columns stack over their panels. At 700px zone padding tightens to 2.75rem and the crosswalk table becomes one paper card per framework, each cell a labelled row. At 520px profile summaries stack fully and filter controls go full width.

## Elevation & Depth

Depth is conveyed by water tone, not by shadow. The frame is flat; sections are told apart by their background step and hairline rules. The one lift in the system belongs to paper: reading panels and the crosswalk float slightly off the water so they read as a separate material.

### Shadow Vocabulary
- **Paper float** (`box-shadow: 0 18px 40px -18px rgba(0,0,0,.55)`): paper panels and the crosswalk scroll container on the frame. Nothing else.
- **Current stop halo** (`box-shadow: 0 0 0 4px rgba(242,245,248,.14)`): the active rail stop.
- **Deep glow** (`box-shadow: 0 0 0 2px rgba(242,245,248,.18)`): filled deep squares on the dark gauge only.

The depth gauge itself uses a vertical gradient from #1D4566 to #040B17, a miniature of the page's descent.

### Named Rules
**The Paper Floats Rule.** Only paper casts a shadow. Panels on the frame (gauge, code map, Seoul list) are outlined with Water Rule, never lifted.

## Shapes

Nearly square. Panels, buttons, selects and the crosswalk use a 3px radius; chips 2px; depth squares 1px. Circles appear only as coverage marks and rail stops. Lines do much of the structural work: hairline dividers between list items, a 2px ink rule on the left of every verbatim quote, a 3rem snow stub plus a water-rule line for each depth label.

## Components

### Buttons
- **Shape:** gently squared (3px), min height 2.5rem, padding 0.45rem 0.9rem, inherits the body face at 0.92rem.
- **Ghost on the frame:** transparent with a 1px Chalk border and Snow text; hover adds an 8% white wash.
- **Ghost on paper:** Ink text with an Ink 2 border; hover fills Paper Shade.
- **Focus:** 2px solid outline offset 3px, Snow on the frame and Ink on paper. There is no filled primary button; actions are quiet.

### Chips
- **Style:** Martian Mono 0.76rem in a 1px Dim Chalk outline (Ink 3 on paper), 2px radius, no fill. Used for document posture beside a framework name (for example "regulatory", "voluntary").

### Cards / Containers
- **Paper panel:** Paper background, Ink text, 3px radius, padding clamp(1.5rem, 3vw, 2.75rem), Paper float shadow.
- **Frame panel:** Water Rule outline, 3px radius, no fill or Water 3 fill, Chalk body text (code map, Seoul list).

### Inputs / Fields
- **Select:** Paper fill, Ink text, 1px Dim Chalk border, 3px radius, 2.5rem tall, a drawn two-triangle chevron in Ink. Labels above in Chalk at 0.85rem.

### Navigation
- **Masthead:** sticky, 3.5rem, Abyss at 94% with blur, Dim Water Rule bottom border. House name in bold sans, version in Martian Mono Chalk, text links in Snow underlined on hover.
- **Dive-profile rail:** a vertical spine of Water Rule with a 0.75rem circle per stop; each stop is a mono depth name in Snow over a plain sans subtitle in Chalk. The current stop fills Snow with a halo. Under 860px it becomes a sideways depth bar with smaller stops and no subtitles.

### Section opener (signature)
The h2 in Headline, then a mono depth label (for example "Thermocline", "The wall") in Chalk, preceded by a 3rem rule in the label colour and followed by a Water Rule line to the column edge. Optional lede in Chalk at 1.1rem.

### Depth marks (signature)
Squares, 9px, 1px radius. Surface is hollow (1.5px outline), mid-water half filled from the left, deep filled. Snow and Dim Chalk on the frame, Ink and Open Mark Grey on paper. Used in the gauge (one square per claim), scale keys, and per-framework mini profiles.

### Coverage marks (signature)
Circles, 15px with a 2px border. Addressed is filled, partially addressed half filled from the left, not addressed open in Open Mark Grey. Each mark is paired with a text label in the cell. In the legend on the frame they render in Snow.

### Crosswalk table
Paper table with a sticky first column, Paper Shade head with a group row ("Across the framework", then "For biological risk") over the provision titles, mono Code references under each title, expandable detail rows. The Code of Practice baseline is not a crosswalk row; it has its own Thermocline section above. Under 700px each framework becomes its own paper card with labelled rows.

### Verbatim quote
A blockquote with a 2px Ink left rule and 1rem indent, followed by a cite line in Ink 3 at 0.82rem ending in the mono claim ID.

## Do's and Don'ts

### Do:
- **Do** give every new section a water step that matches its place in the dive (descent 0 to 5, ascent 3, 2, 1).
- **Do** put any text longer than a short lede on a paper panel, capped at 35rem.
- **Do** set every count, claim ID, reference and date in Martian Mono 500.
- **Do** use squares for depth and circles for coverage, each with a text equivalent so nothing depends on colour alone.
- **Do** place the section depth label on a rule below the h2.
- **Do** keep radii at 3px or less and lift only paper.

### Don't:
- **Don't** use Thermocline Cyan for anything except the Code of Practice baseline.
- **Don't** add small labels or kickers above headings.
- **Don't** use stat tiles, navy callout boxes, or a dense matrix as the opening view.
- **Don't** mix the mark vocabularies: no circles for depth, no squares for coverage.
- **Don't** shadow frame panels or add hues outside the water, chalk, paper and ink families.
- **Don't** use em dashes or en dashes in interface copy (verbatim source quotes keep their publishers' punctuation).
