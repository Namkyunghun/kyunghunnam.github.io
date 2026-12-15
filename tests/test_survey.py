"""Regression checks for the December 2026 web and PDF editions, using only Python."""
from __future__ import annotations
import hashlib
import json
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets/notes/matrix-aware-optimizers'
SLUG='notes/matrix-aware-optimizers.html'

class SurveyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.src=(ROOT/SLUG).read_text(encoding='utf-8')
        cls.bib=(ASSETS/'matrix-aware-optimizers.bib').read_text(encoding='utf-8').strip()
        cls.pdf=(ASSETS/'matrix-aware-optimizers.pdf').read_bytes()
        cls.data=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',cls.src,re.S)[1])
        cls.base=json.loads((ROOT/'site.config.json').read_text(encoding='utf-8'))['url']

    def test_publication_and_revision(self):
        self.assertEqual(self.data['datePublished'],'2026-10-08')
        self.assertEqual(self.data['dateModified'],'2026-12-15')
        self.assertEqual(self.data['numberOfPages'],52)
        self.assertIn('name="citation_publication_date" content="2026/10/08"',self.src)
        self.assertIn('property="article:modified_time" content="2026-12-15"',self.src)
        self.assertIn('Revised 15 December 2026',self.bib)
        self.assertIn(self.base+SLUG,self.bib)

    def test_cards_and_downloads(self):
        for file in ('index.html','notes.html'):
            source=(ROOT/file).read_text(encoding='utf-8')
            self.assertIn('52-page PDF',source)
            self.assertIn('datetime="2026-12-15"',source)
            for dest in [SLUG,SLUG+'#citation','assets/notes/matrix-aware-optimizers/matrix-aware-optimizers.pdf']:
                self.assertIn(f'href="{dest}"',source)
        self.assertIn('download="Matrix-Aware-Optimizers-A-Survey.pdf"',self.src)
        self.assertIn('download="nam2026matrixaware.bib"',self.src)
        self.assertNotRegex(self.src,r'47-page PDF|47 pages')

    def test_pdf_identity(self):
        self.assertTrue(self.pdf.startswith(b'%PDF-'))
        # Rebaseline only after verifying a new author-approved edition.
        self.assertEqual(hashlib.sha256(self.pdf).hexdigest(),'3064c21882cdd18f6a2fdefe5625b1a8b990b6e2abf6b46d1e31fe1d63355713')

    def test_survey_bibtex_copy_matches_download(self):
        visible=re.search(r'<pre id="survey-bibtex"[^>]*><code>(.*?)</code></pre>',self.src,re.S)[1]
        self.assertEqual(visible.strip(),self.bib)
        self.assertIn('data-copy-target="survey-bibtex"',self.src)

    def test_anchor_targets_and_legacy_bookmarks(self):
        ids=set(re.findall(r' id="([^"]+)"',self.src))
        fragments=set(re.findall(r'href="#([^"]+)"',self.src))
        self.assertFalse(fragments-ids)
        for name in ('abstract','TOC','references','refs','citation','equation-48','tab:taxonomy',
                     'sec:reversal','app:transport','tab:theorymap','sec:evidence','tab:evidence'):
            self.assertIn(name,ids)

    def test_citation_order_and_coverage(self):
        keys=re.findall(r'<li class="csl-entry" id="ref-([^"]+)">',self.src)
        self.assertEqual(len(keys),67)
        links=re.findall(r'href="#ref-([^"]+)" role="doc-biblioref">(\d+)</a>',self.src)
        self.assertEqual(set(k for k,_ in links),set(keys))
        for k,n in links:
            self.assertEqual(keys[int(n)-1],k)

    def test_equations_and_native_math(self):
        nums=[int(x) for x in re.findall(r'aria-label="Equation (\d+)"',self.src)]
        self.assertEqual(nums,list(range(1,84)))
        formulas=re.findall(r'<math\b.*?</math>',self.src,re.S)
        self.assertEqual(len(formulas),754)
        for text in formulas:
            formula=ET.fromstring(text)
            self.assertIsNotNone(formula.find('.//{*}annotation[@encoding="application/x-tex"]'))
            self.assertIsNone(formula.find('.//{*}merror'))
        visible=re.sub('<annotation.*?</annotation>','',self.src,flags=re.S)
        self.assertNotRegex(visible,r'\\[a-zA-Z]+|@@M\d+@@|\?\?')

    def test_sections_and_tables(self):
        toc=self.src.split('id="TOC"',1)[1].split('</nav>',1)[0]
        self.assertEqual(toc.count('<li>'),16) # 11 sections, bibliography, 4 appendices
        self.assertEqual(self.src.count('<h3 id="'),63)
        self.assertEqual(self.src.count('<div class="proof">'),12)
        self.assertEqual(re.findall(r'<caption [^>]*><strong>Table (\d+)\.',self.src),[str(n) for n in range(1,12)])
        experiments=self.src.split('id="tab:evidence"',1)[1].split('</tbody>',1)[0].split('<tbody>')[1]
        self.assertEqual(experiments.count('<tr>'),8)

    def test_figures_and_sitemap(self):
        self.assertEqual(self.src.count('<figure '),2)
        for name in ('finite_spectral_map.svg','damped_inverse_power.svg'):
            self.assertIn('/'+name+'"',self.src)
            svg=ET.parse(ASSETS/name).getroot()
            self.assertTrue(svg.findtext('{*}title'))
            self.assertTrue(svg.findtext('{*}desc'))
        tree=ET.parse(ROOT/'sitemap.xml')
        entries={u.findtext('{*}loc'):u.findtext('{*}lastmod') for u in tree.getroot()}
        for suffix in ('','notes.html',SLUG):
            self.assertEqual(entries[self.base+suffix],'2026-12-15')

if __name__=='__main__':
    unittest.main(verbosity=2)
