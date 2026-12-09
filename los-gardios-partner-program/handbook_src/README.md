# Partner Handbook (Hebrew): design source

The source of the designed Hebrew handbook PDF (`../Los_Gardios_Partner_Handbook_HE.pdf`).
Edit the text in `handbook.html` and the styling in `handbook.css`, then rebuild:

```
pip install weasyprint==70.0
python build.py            # → out/Los_Gardios_Partner_Handbook_HE.pdf
```

- **WeasyPrint 70.0 is pinned on purpose.** The original PDF was rendered with it, and
  newer versions break lines differently.
- **Fonts** (`assets/fonts`): Frank Ruhl Libre 300/400/500/700 and EB Garamond 400/500. These
  are static instances cut from the variable fonts. Both families are licensed under the SIL
  Open Font License.
- **Images** (`assets/img`): the logo and the chapter-divider photographs, taken from the
  original PDF.
- **Structure of `handbook.html`:** cover → table of contents → "before you start" → per part:
  divider page (`section.chapter`), explainer pages (`section.explainer`) and full-text sections
  (`section.sec`). Each subsection is a `div.sub` with its letter, its refs box (`aside.refs`),
  its title and its body.
- **Table of contents:** page numbers are computed at build time (`target-counter`), so they
  stay correct after edits.
- **Running header:** set from the hidden `span.rh` at the start of each section.

**Current version: 1.1.** It embeds Amendment No. 1; see the git history for the v1.0 → v1.1
diff. The published PDF is identified by its SHA-256, which is quoted in clause 1.3 of the
agreement. A rebuild is not byte-identical, so after any change, update that clause.

The v1.0 source was reconstructed from the published v1.0 PDF and verified against it. All
911 body lines break identically. Positions match to within about 1pt, except where the
original had layout glitches: on v1.0 pp. 43, 45, 50 and 51 the text started above the
content box, and those pages are laid out correctly here.
