"""Test only disposable profiles, never the developer's client directories."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "st-mancho"
sys.path.insert(0, str(ROOT))
import install


def cli(*args, ok=True, env=None):
    run = subprocess.run([sys.executable, "-B", *args], capture_output=True, env=env)
    if ok != (run.returncode == 0):
        raise AssertionError((run.stdout + run.stderr).decode("utf-8", errors="replace"))
    return run.stdout


def route(*args):
    return json.loads(cli(SKILL / "studio.py", *args))


class PackageTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve() / "Тест profile"
        self.home.mkdir()
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                        CLAUDE_CONFIG_DIR=str(self.home / ".claude"))
        self.links = [self.home / folder / "skills" / "st-mancho" for folder in [".agents", ".claude"]]
        self.assertEqual(subprocess.check_output([sys.executable, "-c",
                         "from pathlib import Path; print(Path.home() == Path.cwd())"],
                         env=self.env, cwd=self.home).strip(), b"True")

    def install_cli(self, *args, ok=True):
        return cli(ROOT / "install.py", *args, ok=ok, env=self.env)

    def test_install_invoke_reinstall_unlink(self):
        self.install_cli("check", ok=False)
        self.install_cli()
        self.install_cli()
        self.install_cli("check")
        for link, prefix in zip(self.links, ["$", "/"]):
            self.assertTrue((link / "SKILL.md").samefile(SKILL / "SKILL.md"))
            r = json.loads(cli(link / "studio.py", "route", prefix + "st-mancho улучшить [26] [44]"))
            self.assertEqual(r["mode"], "улучшить")
            self.assertEqual(r["guides"][0]["id"], 26)
            self.assertEqual(r["ui"][0]["name"], "Liquid Glass")
        self.install_cli("remove")
        self.install_cli("remove")
        self.assertFalse(any(os.path.lexists(p) for p in self.links))
        self.assertTrue((SKILL / "SKILL.md").exists())

    def test_preflight_both_paths(self):
        self.links[1].mkdir(parents=True)
        marker = self.links[1] / "SKILL.md"
        marker.write_bytes(b"owner")
        for action in ["install", "check", "remove"]:
            self.install_cli(action, ok=False)
            self.assertEqual(marker.read_bytes(), b"owner")
            self.assertFalse(os.path.lexists(self.links[0]))

    def test_legacy_output_encoding(self):
        self.env["PYTHONIOENCODING"] = "cp1252"
        output = self.install_cli().decode("utf-8")
        self.assertIn("Тест profile", output)
        self.assertIn("Claude Code OK", output)
        self.assertIn("Codex OK", output)
        self.install_cli("remove")

    def test_rollback(self):
        original = install.register

        def simulated_failure(path):
            if path == self.links[1]:
                raise OSError("fixture")
            original(path)

        with patch.object(install, "register", simulated_failure), self.assertRaisesRegex(OSError, "fixture"):
            install.run(list(zip(["A", "B"], self.links)), "install")
        self.assertFalse(any(os.path.lexists(p) for p in self.links))

    def test_shared_target(self):
        paths = [("A", self.links[0]), ("B", self.links[0])]
        install.run(paths, "install")
        install.run(paths, "remove")
        self.assertFalse(os.path.lexists(self.links[0]))

    def test_scope(self):
        self.assertEqual(len(route("menu")), 10)
        self.assertEqual(len(route("topics")), 25)
        self.assertEqual(len(route("ui")), 9)
        self.assertEqual(route("route", "$st-mancho")["mode"], "редизайн")
        for prefix in ["$st-mancho audit", "/st-mancho проверить", "санҷ", "/st-mancho аудит"]:
            result = route("route", prefix + " [14] [44]")
            self.assertFalse(result["project_write"])
            self.assertTrue(result["audit_only"])
            self.assertNotIn("work", result["ui"][0])
            self.assertNotIn("work", result["guides"][0])
        for args in [("update", "--ui", "44"), ("restore", "--guide", "12"), ("audit", "[99]")]:
            cli(SKILL / "studio.py", "route", *args, ok=False)
        self.assertEqual(route("route", "обновить форму")["mode"], "своё")
        self.assertEqual(route("route", "вернуть кнопку")["mode"], "своё")
        self.assertEqual(route("route", "создать glass")["ui"][0]["id"], 44)
        self.assertEqual(route("route", "audit")["policy"], "read-only")
        cli(SKILL / "studio.py", "route", "audit [99]", ok=False)

    def test_references(self):
        all_rows = route("search")
        self.assertEqual(len({r["id"] for r in all_rows}), 90)
        self.assertTrue(all(r["url"].startswith("https://") for r in all_rows))
        self.assertEqual(route("search", "bilalgursen")[0]["repo"], "bilalgursen/liquid-glass")
        self.assertTrue((SKILL / route("search", "button")[0]["local"] / "glass-button.tsx").is_file())
        ideas = route("ideas", "mobile")
        self.assertNotEqual(ideas["ideas"][0][0], ideas["ideas"][1][0])
        self.assertTrue(set(ideas["reference_ids"]) <= {r["id"] for r in all_rows})
        self.assertEqual(len(list(SKILL.rglob("SKILL.md"))), 1)
        self.assertEqual(len(list((SKILL / "components/liquid-glass").rglob("*.ts*"))), 44)
        for name in ["glass/poster.js", "glass/poster.css", "mobile/tin.svg", "studio.js"]:
            self.assertTrue((SKILL / "examples" / name).is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
