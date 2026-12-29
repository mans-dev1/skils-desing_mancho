"""No model, no UI, no network. All writes under versions/test temporary folder."""
import contextlib, io, json, os, sys, tempfile, unittest, zlib
from pathlib import Path
from unittest.mock import patch
sys.dont_write_bytecode=True
import snapshot as s

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(self.tmp.cleanup)
        d=Path(self.tmp.name).resolve()
        self.project=d/"проект"
        self.project.mkdir()
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(self.project)
        self.addCleanup(setattr,s,"BASE",s.BASE)
        (d/"archive").mkdir()
        s.BASE=d/"archive"/"vault"
        self.a=Path("стиль.css")
        self.a.write_bytes(b"original\r\n")
        self.b=Path("новый файл.tsx")

    def cmd(self, op, *files):
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf):
            s.main([op,*map(str,files)])
        return buf.getvalue()

    def status(self):
        return json.loads(self.cmd("status"))

    def record(self):
        self.cmd("before","--",self.a)
        self.cmd("add","--",self.b)
        self.a.write_bytes(b"new")
        self.b.write_bytes(b"added")
        self.cmd("after")

    def test_restore_and_archive(self):
        self.record()
        self.cmd("restore")
        self.assertEqual(self.a.read_bytes(),b"new")
        self.assertTrue(self.b.exists())
        self.cmd("restore","--apply")
        self.assertEqual(self.a.read_bytes(),b"original\r\n")
        self.assertFalse(self.b.exists())
        self.assertEqual(self.status()["phase"],"empty")
        vault=Path(self.status()["vault"])
        self.assertEqual(s.unpack(vault,s.digest(b"added")), b"added")
        self.assertEqual(len(json.loads((vault/"index.json").read_text())["archived"]),1)

    def test_conflict_preflight(self):
        self.record()
        self.b.write_bytes(b"user changes")
        with self.assertRaisesRegex(ValueError,"Конфликт"):
            self.cmd("restore","--apply")
        self.assertEqual(self.a.read_bytes(),b"new")
        self.assertEqual(self.b.read_bytes(),b"user changes")
        self.assertEqual(self.status()["phase"],"ready")

    def test_recover(self):
        self.record()
        self.cmd("restore","--apply")
        self.b.write_bytes(b"keep user's data")
        restored=self.status()["lastRestored"]
        out=Path(self.cmd("--id",restored,"recover","--",self.b).strip())
        self.assertEqual((out/self.b).read_bytes(),b"added")
        self.assertEqual(self.b.read_bytes(),b"keep user's data")
        self.assertTrue(out.is_relative_to(s.BASE))
        with self.assertRaises(ValueError):
            self.cmd("--id",restored,"recover","--","../bad.css")

    def test_protected_paths(self):
        for f in ["../a.tsx","/a.js","C:x.js",r"C:\bad.css",r"\\host\share\a.css",
                  "dir/./a.js","m.js:x.js","dir/NUL.ts",".env","auth.json","log/secret.js",
                  "a.sqlite","a.db","tokens.json","cookies.json","sessions/test.md","secret.pem",
                  ".git/x.js", "m./a.css",".. /a.css","dir//x.jsx","node_modules/a.js"]:
            with self.subTest(path=f),self.assertRaises(ValueError):
                self.cmd("before","--",f)
        self.assertEqual(self.status()["phase"],"empty")

    def test_protected_content(self):
        self.a.write_text('const apiKey = "example-placeholder";')
        with self.assertRaises(ValueError):
            self.cmd("before","--",self.a)
        self.a.write_bytes(b"\x00\xff")
        with self.assertRaises(ValueError):
            self.cmd("before","--",self.a)

    def test_repeated_file(self):
        with self.assertRaisesRegex(ValueError, "Повтор"):
            self.cmd("before","--",self.a,str(self.a).upper())

    def test_link(self):
        self.b.hardlink_to(self.a)
        with self.assertRaises(ValueError):
            self.cmd("before","--",self.b)

    def test_no_change(self):
        self.cmd("before","--",self.a)
        with self.assertRaises(ValueError):
            self.cmd("before","--",self.a)
        self.cmd("after")
        self.assertEqual(self.status()["depth"],0)

    def test_stack_dedup(self):
        self.record()
        self.cmd("before","--",self.a)
        self.a.write_bytes(b"v2")
        self.cmd("after")
        self.assertEqual(self.status()["depth"],2)
        self.assertEqual(len(list(Path(self.status()["vault"]).glob("?"*64))),4)
        self.cmd("restore","--apply")
        self.assertEqual(self.a.read_bytes(),b"new")
        self.cmd("restore","--apply")
        self.assertEqual(self.a.read_bytes(),b"original\r\n")

    def test_deleted(self):
        self.cmd("before","--",self.a)
        self.a.rename("moved.css")
        self.cmd("after")
        self.cmd("restore","--apply")
        self.assertEqual(self.a.read_bytes(),b"original\r\n")

    def test_crash_resume(self):
        self.record()
        real=s.replace_file
        def replace(p,old,new):
            if p.name==self.b.name:
                raise OSError("busy")
            real(p,old,new)
        with patch.object(s,"replace_file",replace),self.assertRaises(OSError):
            self.cmd("restore","--apply")
        self.assertEqual(self.status()["phase"],"restoring")
        self.cmd("restore","--apply")
        self.assertEqual(self.status()["depth"],0)
        self.assertFalse(self.b.exists())

    def test_archive_corrupt(self):
        self.record()
        (Path(self.status()["vault"])/s.digest(b"added")).write_bytes(zlib.compress(b"bad"))
        with self.assertRaisesRegex(ValueError,"Повреждён"):
            self.cmd("restore","--apply")
        self.assertEqual(self.a.read_bytes(),b"new")

    def test_unaffected(self):
        self.cmd("before","--",self.a,self.b)
        self.a.write_bytes(b"new")
        self.cmd("after")
        self.b.write_bytes(b"user")
        self.cmd("restore","--apply")
        self.assertEqual(self.b.read_bytes(),b"user")

if __name__=="__main__":
    unittest.main(verbosity=2)
