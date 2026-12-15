# Changelog

## Survey revision · 15 December 2026

- Updated the homepage and Notes with the 52-page revised survey and an illustration of Muon's finite singular response.
- Rebuilt the complete article from the revised manuscript with native MathML, 83 numbered equations, 67 references, 11 numbered tables, the stationary-loss comparison, two SVG figures and four appendices.
- Preserved the original article and PDF URLs and previous fragment identifiers. Updated inline and downloadable BibTeX, dates and metadata.
- Added mobile shortcuts and wide-screen section links. The article stays readable without scripts.
- Included the Notes pages and assets in the preview, URL migration tool and public archive. Added survey checks in tests/test_survey.py.

## v2 — 2026-09-07

### Improved
- Refined responsive typography, hero proportions, spacing, and visual hierarchy.
- Kept primary content inside `main`; made the navigation independently sticky.
- Replaced the mobile focus trap with a keyboard-accessible non-modal disclosure.
- Added active-section context, external-window descriptions, and explicit PDF labels.
- Made theme persistence, system reset, no-JavaScript navigation, and partial failure resilient.
- Added clipboard denial/failure handling and a matching downloadable BibTeX file.
- Repaired narrow-screen citation overflow, 200% text navigation, dark-button contrast, and print colors.
- Fixed nested-path 404 resource/home resolution while preserving its skip link.
- Removed external runtime font requests; original image/SVG/PDF files unchanged.

### Added
- Explicit public-file inventory, local HTTP preview, URL migration/checker, deploy-only packaging.
- 20 additional static/HTTP/integrity tests and 28 browser regressions; original 21-test suite retained.
- Validation-only CI, English/Korean usage guides, an as-built audit, and recorded validation output.

### Not changed
- Existing academic content, author/affiliation/profile information, canonical project base,
  original FOAM PDF and nine original assets, four homepage sections, and four legacy redirects.
- No remote repository change or deployment was performed.
