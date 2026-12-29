"""Offline tests: the effects catalog, export into a project, the design check and the mode files."""
import json
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import studio
from library import effects as fx

ALL = fx.effects()
PACKAGE = {'dependencies': {'react': '19', 'motion': '15', 'tailwindcss': '4', 'clsx': '2', 'tailwind-merge': '3'}}


class Effects(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name).resolve()

    def put(self, name, text):
        p = self.dir / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text if isinstance(text, str) else json.dumps(text), 'utf8')

    def test_catalog_entries_are_complete(self):
        self.assertEqual(len({e['id'] for e in ALL}), len(ALL))
        for e in ALL:
            for key in ('title', 'repo', 'path', 'look', 'when', 'instead_of', 'usage', 'adapt'):
                self.assertTrue(e.get(key), (e['id'], key))
            self.assertLessEqual(set(e['place']), set(fx.PLACES))
            self.assertLessEqual(set(e['surface']), {'show', 'work'})
            self.assertIn(e['stack'], ('react', 'any'))

    def test_every_place_has_a_choice(self):
        for place in fx.PLACES:
            self.assertGreaterEqual(len([e for e in ALL if place in e['place']]), 2, place)
        for place in ('hero', 'background', 'scroll', 'text', 'media', 'card', 'transition'):
            self.assertTrue(fx.pick([place], 'any', history={})[place], place)

    def test_every_effect_exports_with_license_and_resolved_imports(self):
        self.put('package.json', PACKAGE)
        for e in ALL:
            out = fx.get(e['id'], 'src/fx/' + e['id'], self.dir)
            folder = self.dir / 'src/fx' / e['id']
            self.assertIn(f"{fx.MARK} {e['id']}", (folder / out['entry']).read_text('utf8')[:400])
            self.assertGreater(len((folder / 'LICENSES.md').read_text('utf8')), 60)
            self.assertIsNone(out['needs'])
            for f in list(folder.glob('*.ts*')):
                for _, _, spec in fx.IMPORT.findall(f.read_text('utf8')):
                    self.assertNotIn('@/registry', spec)
                    if spec.startswith('./'):
                        self.assertTrue(list(folder.glob(spec[2:] + '.*')), (e['id'], spec))

    def test_export_is_safe(self):
        self.put('package.json', PACKAGE)
        self.assertFalse((self.dir / 'fx').exists() or fx.get('tilt', 'fx', self.dir, dry=True)['written'])
        self.assertFalse((self.dir / 'fx').exists())
        fx.get('tilt', 'fx', self.dir)
        fx.get('tilt', 'fx', self.dir)
        self.put('fx/tilt.tsx', '// adapted')
        for bad in (lambda: fx.get('tilt', 'fx', self.dir), lambda: fx.get('tilt', '../out', self.dir), lambda: fx.get('nope', 'fx', self.dir)):
            with self.assertRaises(ValueError):
                bad()
        self.assertEqual((self.dir / 'fx/tilt.tsx').read_text('utf8'), '// adapted')

    def test_plain_project_is_told_about_tailwind(self):
        self.assertEqual(fx.stack_of(self.dir), 'any')
        self.assertIn('Tailwind', fx.get('tilt', 'fx', self.dir)['needs'])
        self.assertIsNone(fx.get('flow-field', 'fx', self.dir)['needs'])
        self.put('package.json', PACKAGE)
        self.assertEqual(fx.stack_of(self.dir), 'react')

    def test_recent_effects_go_last(self):
        first = fx.pick(['hero'], 'any', 1, seed=1, history={})['hero'][0]['id']
        again = fx.pick(['hero'], 'any', 6, seed=1, history={'effects': [{'ids': [first]}]})['hero']
        self.assertEqual(again[-1]['id'], first)

    def test_words_in_three_languages(self):
        for word, place in {'фон': 'background', 'тугма': 'button', 'параллакс': 'scroll', 'сарлавҳа': 'text', 'Hero': 'hero', 'диалог': 'overlay'}.items():
            self.assertEqual(fx.place_of(word), place)
        with self.assertRaises(ValueError):
            fx.place_of('абракадабра')

    def test_check_rejects_default_look_and_accepts_real_use(self):
        self.put('package.json', PACKAGE)
        self.put('src/App.tsx', '<a className="transition-all bg-gradient-to-r from-purple-500 to-blue-500">🚀 Go</a>')
        bad = fx.check(self.dir)
        self.assertFalse(bad['pass'])
        self.assertLessEqual({'transition-all', 'purple-blue', 'emoji-icon', 'effects-missing', 'design-record'}, {f['rule'] for f in bad['findings']})
        ids = ('scroll-scene', 'line-reveal', 'tilt')
        for i in ids:
            fx.get(i, 'src/fx', self.dir)
        self.put('DESIGN.md', '# Design')
        self.put('src/App.tsx', 'export default 1')
        self.assertIn('unused-effect', {f['rule'] for f in fx.check(self.dir)['findings']})
        self.put('src/App.tsx', 'import "./fx/scroll-scene"\nimport "./fx/line-reveal.js"\nimport { Tilt } from "./fx/tilt"\n')
        self.put('src/a.css', '@media (prefers-reduced-motion: reduce) { * { animation: none } }')
        good = fx.check(self.dir)
        self.assertTrue(good['pass'], good['findings'])
        self.assertEqual(good['effects_in_use'], sorted(ids))

    def test_directions_match_the_drawn_words(self):
        d = json.loads((ROOT / 'library/directions.json').read_text('utf8'))
        ids = {e['id'] for e in ALL}
        for kind in ('dashboard', 'mobile', 'desktop', 'brand', 'game', 'app'):
            for seed in range(40):
                for s in studio.choices(kind, [], seed):
                    self.assertLessEqual(set(studio.describe(s)['effects']), ids)

        def lum(c):
            v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
            return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]

        def ratio(a, b):
            a, b = sorted((lum(a), lum(b)), reverse=True)
            return (a + .05) / (b + .05)
        for name, p in d['palettes'].items():
            for a, b in (('ink', 'bg'), ('ink', 'surface'), ('on', 'accent')):
                self.assertGreaterEqual(ratio(p[a], p[b]), 4.5, (name, a, b))

    def route(self, *args):
        with patch.object(sys, 'argv', ['studio.py', 'route', *args]), redirect_stderr(StringIO()):
            return studio.main()

    def test_router_gives_effects_only_where_they_belong(self):
        got = self.route('анимации', '--place', 'фон', 'тугма', '--surface', 'show')
        self.assertEqual(list(got['effects']), ['background', 'button'])
        for args in (('ускорить', '--place', 'hero'), ('анимации', '--place', 'hero', '--surface', 'game'), ('анимации', '--place', 'чепуха')):
            with self.assertRaises(SystemExit):
                self.route(*args)

    def test_ten_modes_have_their_own_procedure(self):
        bodies = {}
        for i, mode in enumerate(studio.MODES, 1):
            path = Path(self.route(mode)['instructions'])
            text = path.read_text('utf8')
            self.assertTrue(path.samefile(studio.entry(i)))
            self.assertGreaterEqual(len(re.findall(r'(?m)^\d+\. ', text)), 5, mode)
            self.assertIn('**Done when**', text)
            bodies[mode] = {line for line in text.split('---', 2)[2].splitlines() if len(line) > 40}
        names = list(bodies)
        for a in names:
            for b in names:
                if a < b:
                    self.assertLessEqual(len(bodies[a] & bodies[b]), 1, (a, b))

    def test_rules_name_only_real_effects(self):
        ids = {e['id'] for e in ALL}
        for f in [ROOT / 'workflow.md', *ROOT.glob('references/*.md'), *ROOT.glob('entry/*/SKILL.md')]:
            text = f.read_text('utf8')
            for ident in re.findall(r'effects\.py" get ([\w-]+)', text):
                self.assertIn(ident, ids, f.name)
        for ident in ('flow-field', 'dither', 'noise-texture', 'card-stack', 'scroll-scene'):
            self.assertIn(ident, ids)


if __name__ == '__main__':
    unittest.main()
