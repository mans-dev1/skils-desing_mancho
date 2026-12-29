"""Register a single checkout with Claude Code and Codex. No network or package manager."""
import argparse
import json
import os
import stat
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "st-mancho"


def client_paths(home):
    claude = Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude")
    return [
        ("Codex", home / ".agents" / "skills" / SKILL.name),
        ("Claude Code", claude.expanduser().absolute() / "skills" / SKILL.name),
    ]


def owned(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    is_link = stat.S_ISLNK(info.st_mode) or (
        os.name == "nt" and getattr(info, "st_reparse_tag", None) == stat.IO_REPARSE_TAG_MOUNT_POINT
    )
    if not is_link or path.resolve(strict=True) != SKILL:
        raise ValueError(f"Conflict at {path}. Keep the existing skill and check its origin.")
    return True


def register(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        env = dict(os.environ, ST_MANCHO_LINK=str(path), ST_MANCHO_SOURCE=str(SKILL))
        shell = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
        subprocess.run([str(shell), "-NoProfile", "-NonInteractive", "-Command",
                        "$ErrorActionPreference='Stop'\n"
                        "New-Item -ItemType Junction -Path $env:ST_MANCHO_LINK "
                        "-Target $env:ST_MANCHO_SOURCE | Out-Null"], env=env, check=True)
    else:
        path.symlink_to(SKILL, target_is_directory=True)


def disconnect(path):
    if owned(path):
        if os.name == "nt" and not path.is_symlink():
            path.rmdir()
        else:
            path.unlink()


def validate():
    if sys.version_info < (3, 10):
        raise ValueError("Use Python 3.10 or newer.")
    if SKILL.is_symlink() or SKILL.resolve() != SKILL:
        raise ValueError("The skill folder must be part of this checkout.")
    for filename in ["SKILL.md", "agents/openai.yaml", "studio.py", "menu.html", "workflow.md",
                     "components/liquid-glass/LICENSE", "references/design.md", "library/ui.json"]:
        if not (SKILL / filename).is_file():
            raise ValueError("Missing " + filename)
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---\nname: st-mancho\ndescription: "):
        raise ValueError("Unexpected skill metadata")
    result = subprocess.check_output([sys.executable, "-B", str(SKILL / "studio.py"),
                                      "route", "audit", "--ui", "44"])
    route = json.loads(result)
    if route["project_write"] or route["ui"][0]["id"] != 44:
        raise ValueError("Router self-test failed")


def run(paths, action):
    if action != "remove":
        validate()
    # Resolve the parent only. Some users deliberately share the two skill directories.
    distinct = {}
    for client, path in paths:
        distinct[path.parent.resolve() / path.name] = path
    pending = [path for path in distinct.values() if not owned(path)]
    if action == "remove":
        for path in distinct.values():
            disconnect(path)
        print("Disconnected. Project files and checkout retained.")
        return
    if action == "check" and pending:
        raise ValueError("Missing skill link: " + str(pending[0]))
    added = []
    try:
        for path in pending:
            register(path)
            added.append(path)
        for client, path in paths:
            if not owned(path) or not (path / "SKILL.md").samefile(SKILL / "SKILL.md"):
                raise ValueError(f"Cannot verify {path}")
    except BaseException:
        for path in reversed(added):
            disconnect(path)
        raise


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "check", "remove"], default="install", nargs="?")
    try:
        action = parser.parse_args().action
        paths = client_paths(Path.home())
        run(paths, action)
        if action != "remove":
            for client, path in paths:
                print(f"{client} OK  {path}")
            print("Open a new chat. Claude Code: /st-mancho    Codex: $st-mancho")
    except (ValueError, OSError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f"ST Mancho: {error}")
