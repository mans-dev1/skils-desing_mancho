"""Run every offline Studio check. Exit code 1 when one fails."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = [sys.executable, '-B']
CHECKS = [PY + ['checks/test_effects.py'], PY + ['checks/test_router.py'], PY + ['checks/test_guides.py'], PY + ['checks/test_ui.py'],
          PY + ['versions/tests.py'], ['node', 'checks/menu.mjs'], PY + ['library/catalog.py', 'verify']]
failed = 0
for cmd in CHECKS:
    if cmd[-1] == 'checks/menu.mjs' and not (ROOT / 'lab/node_modules').is_dir():
        print('SKIP checks/menu.mjs, run npm ci --ignore-scripts in lab first')
        continue
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding='utf8', errors='replace')
    print('PASS' if r.returncode == 0 else 'FAIL', cmd[-1] if cmd[-1] != 'verify' else 'catalog verify', flush=True)
    if r.returncode:
        failed += 1
        print((r.stdout + r.stderr)[-2500:])
sys.exit(bool(failed))
