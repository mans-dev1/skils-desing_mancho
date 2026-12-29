"""Curated Studio effects: pick candidates, export real source into a project, check the result.

Offline. Never runs downloaded code and never installs packages.
"""
import argparse
import hashlib
import json
import posixpath
import random
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
OWN = 'studio/own'
MARK = 'studio-effect:'
HELPER = 'studio-helper'
CODE = ('.tsx', '.jsx', '.ts', '.js', '.mjs', '.vue', '.svelte', '.astro', '.html', '.css', '.scss')
SKIP = {'node_modules', '.git', '.next', 'dist', 'build', 'out', 'coverage', 'vendor', '.svelte-kit', '.nuxt', '.turbo', '.cache'}
IMPORT = re.compile(r'''(\bfrom\s+|\bimport\s+|\bimport\(\s*)(["'])([^"'\n]+)\2''')

# One vocabulary for Russian, Tajik and English briefs.
WORDS = {
    'hero': 'hero герой шапка обложка первый экран аввал асосӣ opening cover',
    'background': 'background bg фон задник замина пушт backdrop',
    'text': 'text текст заголовок матн сарлавҳа title heading typography',
    'scroll': 'scroll скролл прокрутка параллакс parallax story pinned',
    'button': 'button кнопка тугма бутон cta',
    'card': 'card карточка корт карта tile bento',
    'media': 'media фото картинка изображение видео сурат расм image photo video gallery галерея',
    'navigation': 'navigation меню навигация вкладки табы nav menu tabs dock',
    'overlay': 'overlay диалог модалка окно попап dialog modal popover sheet',
    'list': 'list список рӯйхат уведомления feed notifications',
    'data': 'data цифры числа рақам счётчик график number counter stats progress',
    'input': 'input форма поле ввод form field',
    'transition': 'transition переход гузариш morph route page',
    'loading': 'loading загрузка боркунӣ skeleton ai thinking',
}
PLACES = tuple(WORDS)


def effects():
    return json.loads((HERE / 'effects.json').read_text('utf8'))


def place_of(word):
    w = word.casefold().strip()
    for place, names in WORDS.items():
        if w == place or w in names.split():
            return place
    raise ValueError(f'Unknown place "{word}". Use: ' + ', '.join(PLACES))


def by_id(ident):
    found = next((e for e in effects() if e['id'] == ident), None)
    if not found:
        raise ValueError(f'Unknown effect "{ident}". Run: effects.py list')
    return found


def rows():
    return {r['repo']: r for r in json.loads((HERE / 'catalog.json').read_text('utf8')) if r.get('repo')}


class Source:
    """Text files of one reviewed pack, or Studio's own modules."""

    def __init__(self, repo):
        self.repo = repo
        if repo == OWN:
            self.row = {'license': 'MIT', 'url': 'Studio original', 'version': 'local'}
            self.names = {p.name for p in (HERE / 'own').iterdir()}
            return
        self.row = rows()[repo]
        if self.row['status'] != 'source-pack':
            raise ValueError(f'{repo} is not stored locally')
        self.path = HERE / self.row['pack']
        if hashlib.sha256(self.path.read_bytes()).hexdigest() != self.row['sha256']:
            raise ValueError(f'{repo} pack has changed')
        with zipfile.ZipFile(self.path) as z:
            self.names = set(z.namelist())

    def read(self, name):
        if name not in self.names:
            raise ValueError(f'{name} is missing in {self.repo}')
        if self.repo == OWN:
            return (HERE / 'own' / name).read_text('utf8')
        with zipfile.ZipFile(self.path) as z:
            return z.read(name).decode('utf8')

    def license(self):
        if self.repo == OWN:
            return 'Written for Studio. Free to use, change and ship in your projects.'
        name = min((n for n in self.names if re.match(r'(?i)licen[cs]e', n)), key=len)
        return self.read(name)

    def local(self, spec, base):
        """Resolve an in-repository import to a pack path."""
        root = base.split('/registry/')[0] + '/' if '/registry/' in base else ''
        stem = (posixpath.normpath(posixpath.join(posixpath.dirname(base), spec)) if spec.startswith('.')
                else root + spec[2:] if spec.startswith('@/') else None)
        if stem:
            for end in ('', '.tsx', '.ts', '/index.tsx', '/index.ts'):
                if stem + end in self.names and stem + end != stem + '/':
                    return stem + end
        return None


def manifest(project):
    """Package names of the project, nearest package.json upwards from its root."""
    p = project / 'package.json'
    if not p.is_file():
        return set()
    data = json.loads(p.read_text('utf-8-sig'))
    return {n for k in ('dependencies', 'devDependencies', 'peerDependencies') for n in data.get(k, {})}


def stack_of(project):
    """React effects suit React projects. Everything else gets the framework-free modules."""
    return 'react' if manifest(project) & {'react', 'next', 'preact'} else 'any'


def cn_module(project):
    for rel in ('src/lib/utils.ts', 'lib/utils.ts', 'app/lib/utils.ts'):
        p = project / rel
        if p.is_file() and re.search(r'export\s+(?:function|const)\s+cn\b', p.read_text('utf8')):
            return 'export { cn } from "@/lib/utils"\n'
    if {'clsx', 'tailwind-merge'} <= manifest(project):
        return ('import { clsx, type ClassValue } from "clsx"\nimport { twMerge } from "tailwind-merge"\n\n'
                'export const cn = (...inputs: ClassValue[]) => twMerge(clsx(inputs))\n')
    return ('// shortcut: joins classes without resolving Tailwind conflicts, add clsx and tailwind-merge if overrides collide\n'
            'export const cn = (...inputs: unknown[]) => inputs.flat().filter((x) => typeof x === "string" && x).join(" ")\n')


def plan(ident, project):
    """Build every output file in memory: {name: text}, plus what the project still needs."""
    fx = by_id(ident)
    src = Source(fx['repo'])
    files, npm, shadcn = {}, set(), set()
    queue, seen = [fx['path']], {}

    def target(path):
        if path not in seen:
            name = posixpath.basename(path)
            if name in seen.values():
                name = posixpath.basename(posixpath.dirname(path)) + '-' + name
            seen[path] = name
            queue.append(path)
        return './' + re.sub(r'\.tsx?$', '', seen[path])

    seen[fx['path']] = posixpath.basename(fx['path'])
    done = set()
    while queue:
        path = queue.pop()
        if path in done:
            continue
        done.add(path)

        def swap(m):
            lead, quote, spec = m.groups()
            if re.fullmatch(r'@/(?:registry/)?lib/utils', spec):
                files.setdefault('cn.ts', cn_module(project))
                return f'{lead}{quote}./cn{quote}'
            ui = re.fullmatch(r'@/components/ui/([\w-]+)', spec)
            if ui:
                shadcn.add(ui[1])
                return m[0]
            if spec.startswith(('.', '@/')):
                inner = src.local(spec, path)
                if not inner:
                    raise ValueError(f'{ident}: cannot resolve {spec}')
                return f'{lead}{quote}{target(inner)}{quote}'
            if not re.match(r'react(?:-dom)?(?:/|$)', spec):
                npm.add('/'.join(spec.split('/')[:2 if spec[0] == '@' else 1]))
            return m[0]

        text = src.read(path).replace('\r\n', '\n')
        if src.repo != OWN:
            text = IMPORT.sub(swap, text)
            # Helpers can serve several effects, so only the entry file names the effect.
            tag = f'{MARK} {ident}' if path == fx['path'] else HELPER
            head = f'// {tag} | {src.repo}@{src.row["version"][:12]} | {src.row["license"]}, see LICENSES.md\n'
            first = re.match(r'\s*(["\'])use client\1;?[ \t]*\n', text)
            text = (first[0].lstrip() + head + text[first.end():]) if first else head + text
        files[seen[path]] = text
    if fx.get('css'):
        files[ident + '.css'] = f'/* {MARK} {ident} */\n' + fx['css'].strip() + '\n'
    have = manifest(project)
    return fx, src, files, sorted(npm - have), sorted(shadcn), sorted(npm)


def get(ident, to, project=None, dry=False):
    project = (project or Path.cwd()).resolve()
    folder = (project / to).resolve()
    if not folder.is_relative_to(project) or folder == project:
        raise ValueError('--to must be a folder inside the current project')
    fx, src, files, missing, shadcn, _ = plan(ident, project)
    notice = f'## {src.repo}\n'
    license_file = folder / 'LICENSES.md'
    old = license_file.read_text('utf8') if license_file.is_file() else ''
    if notice not in old:
        files['LICENSES.md'] = (old + '\n' if old else '# Third-party sources\n\n') + (
            f'{notice}\n{src.row["url"]} at {src.row["version"]}\n\n{src.license().strip()}\n')
    clash = [n for n, t in files.items() if n not in ('LICENSES.md', 'cn.ts') and (folder / n).is_file()
             and (folder / n).read_text('utf8') != t]
    if clash:
        raise ValueError('Already adapted in this project, edit in place: ' + ', '.join(clash))
    rel = [(folder / n).relative_to(project).as_posix() for n in files]
    if not dry:
        folder.mkdir(parents=True, exist_ok=True)
        for n, t in files.items():
            if n == 'cn.ts' and (folder / n).is_file():
                continue
            (folder / n).write_text(t, 'utf8', newline='\n')
    css = ident + '.css'
    needs = None
    if src.repo != OWN and 'tailwindcss' not in manifest(project):
        needs = 'Styled with Tailwind v4 classes, which this project does not have. Pick with --stack any or rewrite the classes as CSS.'
    return {'effect': ident, 'written': not dry, 'files': rel, 'entry': posixpath.basename(fx['path']),
            'import_css': f'Import {css} once, after Tailwind.' if css in files else None,
            'missing_packages': missing, 'shadcn_components': shadcn, 'needs': needs,
            'usage': fx['usage'], 'adapt': fx['adapt'], 'guard': fx.get('guard')}


def memory():
    import studio
    return studio.read()


def pick(places, stack=None, n=3, surface=None, seed=None, history=None):
    """Return the strongest fitting candidates per place. Recently used ones go last."""
    stack = stack or stack_of(Path.cwd())
    recent = [i for h in (memory() if history is None else history).get('effects', [])[-12:] for i in h['ids']]
    rng = random.Random(seed)
    out, shown = {}, set()
    for place in dict.fromkeys(places):
        fit = [e for e in effects() if place in e['place'] and (e['stack'] == 'any' or e['stack'] == stack)
               and (not surface or surface in e['surface'])]
        rng.shuffle(fit)
        fit.sort(key=lambda e: (e['id'] in shown, recent.count(e['id']), e['place'].index(place)))
        out[place] = [{k: e[k] for k in ('id', 'look', 'when', 'instead_of', 'weight')} for e in fit[:n]]
        shown.update(e['id'] for e in fit[:n])
    return out


# --- check -----------------------------------------------------------------

RULES = [
    ('transition-all', 'fail', r'transition\s*:\s*all\b|\btransition-all\b', 'Name the exact properties.'),
    ('scale-zero', 'fail', r'(?:from|0%)\s*\{[^}]*scale\(0\)|initial=\{\{[^}]*scale:\s*0\s*[,}]', 'Start from 0.92–0.97 with opacity.'),
    ('layout-animation', 'fail', r'transition(?:-property)?\s*:\s*[^;{}]*\b(?:width|height|top|left|margin|padding)\b', 'Move with transform or clip-path.'),
    ('purple-blue', 'fail', r'from-(?:purple|violet|indigo|fuchsia)-\d+[^"\'`]*to-(?:blue|cyan|pink|indigo|purple)-\d+', 'Take color from the product, its material or its light.'),
    ('emoji-icon', 'fail', '(?:<(?:button|a|span|i|div|li|h[1-6])\\b[^>]*>)\\s*[\U0001F300-\U0001FAFF\u2728\u26A1\u2B50\u2705]', 'Use one icon family or a drawn mark.'),
    ('filler-copy', 'fail', r'(?i)lorem ipsum|\bJohn Doe\b|\bAcme\b', 'Use real or clearly labelled sample content.'),
    ('hype-copy', 'warn', r'(?i)\b(?:revolutionize|unleash|seamless(?:ly)?|next-gen|elevate your|supercharge)\b|революционн|нового поколения', 'State the concrete result.'),
    ('gradient-text', 'warn', r'bg-clip-text[^"\'`]*text-transparent|text-transparent[^"\'`]*bg-clip-text', 'Keep for one word at most.'),
    ('fade-up', 'warn', r'initial=\{\{\s*opacity:\s*0,\s*y:\s*\d+\s*\}\}', 'Default entrance. Replace with a picked effect or remove.'),
]


def sources(project, paths=()):
    roots = [(project / p).resolve() for p in paths] or [project]
    for root in roots:
        if not root.is_relative_to(project) or not root.exists():
            raise ValueError(f'Path is not in the project: {root.name}')
        for p in ([root] if root.is_file() else sorted(root.rglob('*'))):
            parts = p.relative_to(project).parts
            if p.suffix in CODE and p.is_file() and not SKIP & set(parts) and '.min.' not in p.name and p.stat().st_size < 600_000:
                yield p


# Smallest number of distinct effects that makes the change visible, by mode and surface.
NEED = {('редизайн', 'show'): 3, ('создать', 'show'): 3, ('анимации', 'show'): 2,
        ('редизайн', 'work'): 1, ('создать', 'work'): 1, ('анимации', 'work'): 1}


def check(project=None, mode='редизайн', surface='show', paths=(), save=False):
    project = (project or Path.cwd()).resolve()
    known = {e['id'] for e in effects()}
    everything = {p: p.read_text('utf8', 'ignore') for p in sources(project)}
    scope = {p: everything.get(p, '') for p in sources(project, paths)} if paths else everything
    marks = {}
    for p, t in everything.items():
        for ident in re.findall(re.escape(MARK) + r'\s*([a-z0-9-]+)', t):
            if ident in known:
                marks.setdefault(ident, set()).add(p)
    used, idle = [], []
    for ident, homes in marks.items():
        stem = re.escape(Path(by_id(ident)['path']).stem)
        ref = re.compile(r'''["'][^"'\n]*/''' + stem + r'''(?:\.\w+)?["']''')
        (used if any(ref.search(t) for p, t in everything.items() if p not in homes) else idle).append(ident)
    findings = []
    for p, t in scope.items():
        if MARK in t[:400] or HELPER in t[:400]:
            continue  # Reviewed component source, not the product's own code.
        for name, level, rx, fix in RULES:
            for m in list(re.finditer(rx, t))[:3]:
                findings.append({'rule': name, 'level': level, 'file': p.relative_to(project).as_posix(),
                                 'line': t.count('\n', 0, m.start()) + 1, 'fix': fix})
    body = '\n'.join(everything.values())
    moves = re.search(r'@keyframes|\banimate\(|motion/react|framer-motion|requestAnimationFrame', body)
    if moves and not re.search(r'prefers-reduced-motion|useReducedMotion|reducedMotion|motion-reduce:|motion-safe:', body):
        findings.append({'rule': 'reduced-motion', 'level': 'fail', 'file': '-', 'line': 0,
                         'fix': 'Add a still version for prefers-reduced-motion.'})
    if idle:
        findings.append({'rule': 'unused-effect', 'level': 'fail', 'file': '-', 'line': 0,
                         'fix': 'Exported but never imported: ' + ', '.join(sorted(idle))})
    need = NEED.get((mode, surface), 0)
    if len(used) < need:
        findings.append({'rule': 'effects-missing', 'level': 'fail', 'file': '-', 'line': 0,
                         'fix': f'{len(used)} of {need} catalog effects in use. Run pick, then get.'})
    if mode in ('редизайн', 'создать') and not (project / 'DESIGN.md').is_file():
        findings.append({'rule': 'design-record', 'level': 'fail', 'file': 'DESIGN.md', 'line': 0,
                         'fix': 'Record the chosen direction, tokens and effects.'})
    ok = not any(f['level'] == 'fail' for f in findings)
    if save and ok and used:
        import studio
        with studio.write() as d:
            d.setdefault('effects', []).append({'project': studio.project(), 'ids': sorted(used)})
    return {'pass': ok, 'effects_in_use': sorted(used), 'findings': findings, 'files_checked': len(scope),
            'not_checked': 'Rendering, taste and behavior. Look at the running screen.'}


def main():
    sys.stdout.reconfigure(encoding='utf8')
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest='action', required=True)
    s = sub.add_parser('pick')
    s.add_argument('--place', nargs='+', required=True)
    s.add_argument('--stack', choices=['react', 'any'], help='read from package.json by default')
    s.add_argument('--surface', choices=['show', 'work'])
    s.add_argument('--n', type=int, choices=range(1, 7), default=3)
    s = sub.add_parser('list')
    s.add_argument('--place')
    s = sub.add_parser('get')
    s.add_argument('id')
    s.add_argument('--to', required=True)
    s.add_argument('--dry', action='store_true')
    s = sub.add_parser('check')
    s.add_argument('--mode', default='редизайн')
    s.add_argument('--surface', choices=['show', 'work', 'native', 'game'], default='show')
    s.add_argument('--paths', nargs='*', default=[])
    s.add_argument('--save', action='store_true')
    a = p.parse_args()
    try:
        if a.action == 'pick':
            result = pick([place_of(w) for w in a.place], a.stack, a.n, a.surface)
        elif a.action == 'list':
            place = a.place and place_of(a.place)
            result = [f"{e['id']} · {'/'.join(e['place'])} · {e['title']}" for e in effects() if not place or place in e['place']]
        elif a.action == 'get':
            result = get(a.id, a.to, dry=a.dry)
        else:
            import studio
            result = check(mode=studio.route(a.mode), surface=a.surface, paths=a.paths, save=a.save)
    except ValueError as error:
        p.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=1))
    if a.action == 'check' and not result['pass']:
        sys.exit(1)


if __name__ == '__main__':
    main()
