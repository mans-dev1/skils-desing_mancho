"""Offline regression tests for Studio UI selection, evidence and maintenance."""
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stderr
import hashlib
import io
import json
import re
import sys
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import studio
from library import catalog, guides, selection


class StudioUI(unittest.TestCase):
    def route(self, text, *flags):
        with patch.object(sys,'argv',['studio.py','route',text,*flags]), redirect_stderr(io.StringIO()):
            return studio.main()

    def test_all_clients_share_the_same_rules(self):
        for base in ('.agents/skills','.claude/skills','.gemini/config/skills'):
            for i in range(1,11):
                name='studio' if i==1 else f'studio-{i:02}'
                self.assertTrue((Path.home()/base/name/'SKILL.md').samefile(ROOT/'entry'/name/'SKILL.md'))

    def test_scope_and_combinations(self):
        entries=selection.specs()
        self.assertEqual([x['id'] for x in entries],list(range(36,44)))
        for prefix in ('/','$'):
            for mode in range(1,11):
                cmd=prefix+('studio редизайн' if mode==1 else f'studio-{mode:02}')
                self.assertEqual(self.route(cmd)['ui'],[])
                for entry in entries:
                    n=entry['id']
                    if mode in (7,10):
                        for value, flags in [(f'{cmd} [{n}]',()), (cmd,('--ui',str(n)))]:
                            with self.assertRaises(SystemExit):
                                self.route(value,*flags)
                        continue
                    result=self.route(f'{cmd} [{n}]')
                    self.assertEqual(result,self.route(cmd,'--ui',str(n)))
                    self.assertEqual(result['mode'],tuple(studio.MODES)[mode-1])
                    self.assertEqual([j['id'] for j in result['ui']],[n])
                    self.assertEqual(result['project_write'],mode!=6)
                    self.assertEqual('work' in result['ui'][0],mode!=6)
                    self.assertEqual(result['ui'][0]['selection'],'requested')
        result=self.route('$studio-06 [14] [39] [37] [39]')
        self.assertEqual([j['id'] for j in result['ui']],[39,37])
        self.assertEqual(result['guides'][0]['id'],14)
        self.assertEqual(result['policy'],'read-only')
        self.assertTrue(result['audit_only'])
        for bad in ['[44]','[99]']:
            with self.assertRaises(SystemExit):
                self.route('своё '+bad)

    def test_match_without_accidental_mode_changes(self):
        for item in selection.specs():
            match=self.route('своё '+item['name'])['ui']
            self.assertIn(item['id'],[r['id'] for r in match])
            self.assertTrue(all(r['selection']=='suggestion' for r in match))
        self.assertEqual(self.route('создать 40 экранов')['ui'],[])
        self.assertEqual(self.route('создать tabswitch')['ui'],[])
        self.assertEqual(self.route('своё [42] motion')['ui'][0]['id'],42)
        self.assertEqual(self.route('проверить палитра команд')['ui'][0]['id'],42)
        self.assertEqual(self.route('$studio обновить цену')['mode'],'своё')
        self.assertEqual(self.route('$studio вернуть кнопку')['mode'],'своё')

    def test_english_rules_and_local_links(self):
        for f in [ROOT/'workflow.md',*ROOT.glob('references/*.md'),*ROOT.glob('entry/*/SKILL.md'),
                  ROOT/'library/README.md',ROOT/'integrations/README.md',ROOT/'versions/README.md']:
            # The folder of the installation may contain any letters.
            text=f.read_text('utf8').replace(ROOT.as_posix(),'STUDIO')
            if f.name=='SKILL.md':
                text=text.split('---',2)[2]
            body=re.sub(r'\x60[^\x60]+\x60|«/studio [^»]+»','',text)
            self.assertNotRegex(body,r'[А-Яа-яЁё]',str(f))
            for link in re.findall(r'\]\(([^)]+)\)',text):
                if '://' not in link:
                    self.assertTrue((f.parent/link).is_file(),link)
        for topic in guides.topics()+selection.specs():
            for key in ['work','check']+(['when'] if 'when' in topic else []):
                self.assertNotRegex(topic[key],r'[А-Яа-яЁё]')
                self.assertGreater(len(topic[key].split()),8)
        data=json.loads((ROOT/'menu.html').read_text('utf8').split('const uiOptions=')[1].splitlines()[0])
        self.assertEqual(data,[[x['id'],x['title'],x['name']] for x in selection.specs()])

    def test_installed_and_rollback_catalog(self):
        for filename in ['catalog.json','previous.json']:
            rows=catalog.read(catalog.R/filename)
            catalog.check_ui(rows)
            for item in selection.specs():
                exact=[r for r in rows if r['repo']==item['repo']]
                self.assertEqual(len(exact),1)
                row=exact[0]
                self.assertIn(item['supplied'],row['original'])
                if row.get('pack'):
                    pack=catalog.R/row['pack']
                    self.assertEqual(hashlib.sha256(pack.read_bytes()).hexdigest(),row['sha256'])
                    with zipfile.ZipFile(pack) as z:
                        self.assertIsNone(z.testzip())
                        self.assertTrue(any(n.lower().startswith('license') for n in z.namelist()))
                for pkg in row.get('lab',[]) if (catalog.LAB/'node_modules').is_dir() else []:
                    self.assertEqual((catalog.LAB/'node_modules'/pkg['name']/'package.json').is_file(),True)
        self.assertEqual(catalog.REPOS['dip/cmdk']['original'],['http://github.com/pacocoursey/cmdk'])

    def test_apache_license_directory(self):
        data={'repo':'apache/echarts','url':'https://github.com/apache/echarts'}
        def stub(url,*args):
            if url==data['url']:
                return url,('<title>Chart</title> "currentOid":"'+'a'*40+'" "path":"licenses" "path":"LICENSE"').encode()
            self.assertTrue(url.endswith('/LICENSE'),url)
            return url,b'Apache License\nVersion 2.0, January 2004\nhttps://www.apache.org/licenses/'
        with patch.object(catalog,'get',side_effect=stub):
            self.assertEqual(catalog.inspect(data)['license'],'Apache-2.0')

    def test_targeted_refresh_keeps_unrelated_rows(self):
        rows=catalog.read(catalog.R/'catalog.json')
        subset={s['repo'] for s in selection.specs()}
        old={r['repo']:r for r in rows if r['repo'] in subset}
        def stub(obj):
            self.assertIn(obj['repo'],subset)
            return old[obj['repo']]
        with patch.object(catalog,'inspect',side_effect=stub):
            self.assertEqual(catalog.update_ui(rows),rows)
        sample=next(r.copy() for r in rows if r['repo']=='magicuidesign/magicui')
        sample['license']='review'
        with patch.object(catalog,'inspect',return_value=sample):
            with self.assertRaises(ValueError):
                catalog.update_ui(rows)


if __name__=='__main__':
    unittest.main(verbosity=2)
