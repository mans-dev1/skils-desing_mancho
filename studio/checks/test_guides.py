"""Regression checks for the ten shortcuts and 25 embedded topics."""
import io
import json
import sys
import unittest
import zipfile
from contextlib import redirect_stderr
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import studio
from library import guides


class GuideTests(unittest.TestCase):
    @unittest.skipIf(guides.PACK.is_file(), 'the full archive is present')
    def test_package_without_archive(self):
        for row in guides.topics():
            text = guides.read(row['id'])
            self.assertIn(row['work'], text)
            self.assertIn('https://github.com/openai/plugins/', text)

    @unittest.skipUnless(guides.PACK.is_file(), 'the archive is not part of the public package')
    def test_reference_material(self):
        meta = guides.verify()
        self.assertEqual(meta['topics'], 25)
        for row in guides.topics():
            text = guides.read(row['id'])
            self.assertIn('description:', text)
            self.assertTrue(row['check'] and row['work'])
            self.assertIn('SKILL.md', guides.read(row['id'], listing=True))
        self.assertIn('Gantt', guides.read(23, 'references/gantt-interaction-patterns.md'))
        self.assertIn('Phaser', guides.read(31, '../../references/phaser-architecture.md'))
        for path in ['../../../openai-developers/skills/agents-sdk/SKILL.md',
                     '../../scripts/build_sprite_edit_canvas.py', 'C:/outside.txt']:
            with self.assertRaises(ValueError):
                guides.read(33, path)

    def cli(self, *args):
        with patch.object(sys, 'argv', ['studio.py','route', *args]), redirect_stderr(io.StringIO()):
            return studio.main()

    def test_commands(self):
        for p in '$/':
            for n, mode in enumerate(studio.MODES, 1):
                command = p + ('studio' if n == 1 else f'studio-{n:02}')
                result = self.cli(command)
                self.assertEqual(result['mode'], mode)
                self.assertEqual(result['project_write'], n not in (6, 7))
                self.assertEqual(result['guides'], [])
                if n in (7, 10):
                    for marker in ('[11]', '[26]', '[35]'):
                        with self.assertRaises(SystemExit):
                            self.cli(command + ' ' + marker)
                    self.assertEqual(result['topics'], {})
                    with self.assertRaises(SystemExit):
                        self.cli(command, '--guide', '26')
                    continue
                for row in guides.topics():
                    key = row['id']
                    if n in row['modes']:
                        self.assertEqual(self.cli(command + f' [{key}]')['guides'], [row])
                        self.assertEqual(self.cli(p+'studio '+mode+' '+row['slug'])['guides'], [row])
                        if n == 6:
                            self.assertEqual(self.cli(command + f' [{key}]')['policy'], 'read-only')
                    else:
                        with self.assertRaises(SystemExit):
                            self.cli(command,'--guide',str(key))

    def test_topics(self):
        self.assertEqual([r['id'] for r in self.cli('создать','--guide','31','34','35','31')['guides']], [31,34,35])
        self.assertEqual(self.cli('/studio-09 25 дней')['guides'], [])
        self.assertEqual(self.cli('/studio-06 [14]')['mode'], 'проверить')
        self.assertEqual(self.cli('$studio обновить цену')['mode'], 'своё')
        with self.assertRaises(SystemExit):
            self.cli('своё','--guide','36')

    def test_menu_sync(self):
        html = (ROOT/'menu.html').read_text('utf8')
        data = json.loads(html.split('const topics=')[1].splitlines()[0])
        rows = guides.topics()
        self.assertEqual(data, [[r['id'],r['title'],r['modes']] for r in rows])
        self.assertEqual(len(set(r['slug'] for r in rows)), 25)
        self.assertTrue(all(9 in r['modes'] and 7 not in r['modes'] and 10 not in r['modes'] for r in rows))


if __name__ == '__main__':
    unittest.main(verbosity=2)

