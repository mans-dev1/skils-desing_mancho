import sys, tempfile, unittest, io, json, os
from contextlib import redirect_stdout,redirect_stderr
from unittest.mock import patch
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import studio as s
class Tests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory(dir=s.ROOT/'checks')
        self.addCleanup(t.cleanup)
        self.original=s.STATE
        s.STATE=Path(t.name)
    def tearDown(self):s.STATE=self.original
    def runcli(self,*args):
        with patch.object(sys,'argv',['studio.py',*args]),redirect_stderr(io.StringIO()):return s.main()
    def test_routing(self):
        for m in s.MODES:
            self.assertEqual(self.runcli('route','/studio '+m)['mode'],m)
        for x in ['/studio','$studio','']:self.assertEqual(s.route(x),'редизайн')
        for x in ['/studio Найди стиль для плеера','/studio вернуть кнопку на место','/studio обновить цену']:self.assertEqual(s.route(x),'своё')
        for x in ['проверить','обновить']:self.assertFalse(self.runcli('route',x)['project_write'])
        self.assertFalse((s.STATE/'studio.json').exists())
    def test_variety(self):
        for kind in s.layouts:
            series=[]
            for seed in range(18):
                a,b=s.choices(kind,series,seed)
                self.assertNotEqual(a[0],b[0]);self.assertNotEqual(a[5],b[5])
                self.assertNotIn(a,[x['signature'] for x in series])
                series.append({'signature':a})
    def test_history(self):
        d=self.runcli('ideas','mobile')
        cmd=['accept','mobile','--seed',str(d['seed']),'--pick','2','--key','0']
        self.assertEqual(self.runcli(*cmd),d['ideas'][1])
        with self.assertRaises(SystemExit):self.runcli(*cmd)
        self.assertEqual(len(s.read()['history']),1)
    def test_memory(self):
        self.runcli('remember','Графит','--key','palette')
        self.runcli('remember','Меньше шума','--key','density','--approved-global')
        self.assertEqual(len(self.runcli('rules')),2)
        with patch.object(s,'project',return_value='different'):self.assertEqual(self.runcli('rules'),['Меньше шума'])
        with self.assertRaises(SystemExit):self.runcli('remember','https://example.org','--key','no')
if __name__=='__main__':unittest.main(verbosity=2)
