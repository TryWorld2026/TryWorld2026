"""Guard the TryWorld brand hero and its README wiring."""

from pathlib import Path
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parent.parent
MARK = (
    'M49 17C43 34 39 56 42 73C44 88 54 98 67 99'
    'M17 40C35 34 52 28 66 35C83 44 77 82 92 86'
    'C101 89 110 64 117 63C123 64 126 85 139 86C154 88 169 55 174 43'
)
BONE, GREEN, RETIRED_TEAL = '#F2EEE6', '#24564E', '#087f82'
RAW = 'https://raw.githubusercontent.com/TryWorld2026/TryWorld2026/main/assets'
HERO = 'hero-crt.gif'
# name -> (viewBox, colours the file must carry)
BRAND_MARKS = {
    'brand/avatar.svg': ('0 0 512 512', (BONE, GREEN)),
    'brand/signature-green.svg': ('0 0 192 116', (GREEN,)),
    'brand/signature-light.svg': ('0 0 192 116', (BONE,)),
}


class BrandHeroTests(unittest.TestCase):
    def svg(self, name):
        path = ROOT / 'assets' / name
        self.assertTrue(path.is_file(), f'{name} is missing')
        return path.read_text(encoding='utf-8')

    def test_hero_is_a_gif(self):
        path = ROOT / 'assets' / HERO
        self.assertTrue(path.is_file(), f'{HERO} is missing')
        with path.open('rb') as stream:
            self.assertIn(stream.read(6), (b'GIF87a', b'GIF89a'), f'{HERO} is not a GIF')

    def test_brand_marks_reuse_the_official_tw_geometry(self):
        for name, (viewbox, _) in BRAND_MARKS.items():
            with self.subTest(name=name):
                svg = self.svg(name)
                ET.fromstring(svg)  # must stay well-formed XML for GitHub's SVG renderer
                self.assertIn(f'viewBox="{viewbox}"', svg)
                self.assertEqual(svg.count(MARK), 1, 'the mark must reuse the approved tw geometry verbatim')
                self.assertIn('aria-label="试界 TryWorld"', svg, 'accessible label required')

    def test_brand_marks_use_the_approved_palette(self):
        for name, (_, colors) in BRAND_MARKS.items():
            with self.subTest(name=name):
                svg = self.svg(name)
                for color in colors:
                    self.assertIn(color, svg, f'{color} missing from {name}')
                self.assertNotIn(RETIRED_TEAL, svg, 'the retired teal must not return')

    def test_readmes_point_at_the_hero(self):
        for readme in ('README.md', 'README.zh-CN.md'):
            with self.subTest(readme=readme):
                text = (ROOT / readme).read_text(encoding='utf-8')
                self.assertIn(f'{RAW}/{HERO}', text)
                self.assertEqual(text.count('CONTRIBUTIONS:START'), 1)
                self.assertEqual(text.count('CONTRIBUTIONS:END'), 1)

    def test_readmes_link_the_live_site_once(self):
        for readme in ('README.md', 'README.zh-CN.md'):
            with self.subTest(readme=readme):
                text = (ROOT / readme).read_text(encoding='utf-8')
                self.assertEqual(text.count('https://tryworld.com.cn'), 2, 'nav link plus footer only')


if __name__ == '__main__':
    unittest.main()
