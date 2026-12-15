# Kyunghun Nam · Personal site

The home page presents research directions, FOAM, writing and contact information. The Notes section includes the complete web edition of *Matrix-Aware Optimizers: A Survey*, revised 15 December 2026. See [README.ko.md](README.ko.md) for Korean deployment instructions.

## Publish

The public website runs directly from static files. It requires no server-side code or build step. For publishing, extract the contents of the Pages ZIP into the directory served by your hosting provider. Keep `index.html`, `.nojekyll`, `notes.html`, `notes/` and `assets/` at that directory's top level. Preserve any custom-domain settings and existing `CNAME` file.

The full source ZIP also includes tests, tools and documentation. To create a fresh public ZIP after editing, run the following from the directory containing `index.html` with Python 3.10 or later.

```sh
python tools/set_site_url.py --check
python tools/package_site.py
```

The resulting `dist/site-publish.zip` contains 30 public files, plus `CNAME` if present. Files outside the explicit inventory in `tools/site_utils.py` stay out of this package.

## Preview and change the base URL

Run `python tools/serve.py` and open [the local home page](http://127.0.0.1:8000/). The configured project path also works locally. The preview serves only public files. Stop it with Ctrl+C.

The supplied base is `https://namkyunghun.github.io/kyunghunnam.github.io/`. For a move to another site, run the following with your actual HTTPS base and review the resulting changes.

```sh
python tools/set_site_url.py --url https://example.org/research/
python tools/set_site_url.py --check
```

This synchronizes the configuration, absolute metadata, survey citation, sitemap, robots and 404 links. It leaves hosting settings and DNS unchanged.

## Edit

| File | Contents |
| --- | --- |
| `index.html` | Personal profile, research, FOAM, latest writing and structured data |
| `notes.html` | Notes index with the article summary |
| `notes/matrix-aware-optimizers.html` | Full HTML article, MathML, bibliography, appendices and citation |
| `assets/notes/matrix-aware-optimizers/` | PDF, BibTeX and the two SVG plots. The PNGs preserve earlier links. |
| `styles.css`, `notes.css`, `common.js` | Shared styles, article layout and optional interactions |
| `assets/papers/` | Original FOAM paper and citation |
| `sitemap.xml` | Canonical pages and modification dates |

The web article is a standalone static edition. When revising it, update both the HTML and PDF, article metadata, both summary cards, downloadable and inline BibTeX, and sitemap. Keep existing fragment identifiers when possible. The MathML contains TeX annotations. Readers can also use the PDF for the typeset layout and page numbers.

The original article date is 8 October 2026. The web posting date is 9 October 2026. The revision date is 15 December 2026.

## Validate

```sh
python -m unittest discover -s tests -p 'test_site*.py' -v
python tests/test_survey.py
node --check common.js
```

The survey tests check edition-specific data including the PDF digest, internal references, citation order, equation numbers, MathML structure, diagrams and tables. Update their expectations after verifying a replacement manuscript. Optional browser checks require a local Playwright browser.

```sh
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python tests/test_browser.py
```

The September audit and historical logs in `docs/validation/` refer to the earlier home page. The current release changes are recorded in [CHANGELOG.md](CHANGELOG.md).
