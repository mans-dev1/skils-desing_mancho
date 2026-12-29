"""Read-only Studio topic selection and offline reference reader."""
import argparse
import hashlib
import json
import posixpath
import re
import sys
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent / 'openai'
PACK = BASE / 'sources.zip'
GROUPS = ('Дизайн', 'OpenAI', 'Графики', 'Веб', 'Игры')


def load(name):
    return json.loads((BASE / name).read_text('utf8'))


def topics():
    return load('topics.json')


def select(mode, requested=(), phrase=''):
    rows = topics()
    if mode in (7, 10):
        if requested or re.search(r'\[(?:1[1-9]|2[0-9]|3[0-5])\]', phrase):
            raise ValueError('Обновление и откат изолированы от заданий')
        return {'policy': 'verify-library' if mode == 7 else 'restore-only',
                'topics': {}, 'guides': []}
    allowed = {r['id']: r for r in rows if mode in r['modes']}
    ids = list(requested)
    for n in re.findall(r'\[(1[1-9]|2[0-9]|3[0-5])\]', phrase):
        ids.append(int(n))
    if not ids:
        for n, r in allowed.items():
            if re.search(r'(?<![\w-])' + re.escape(r['slug']) + r'(?![\w-])', phrase, re.I):
                ids.append(n)
    if set(ids) - set(allowed):
        raise ValueError('Тема недоступна в этом режиме. Проверьте номер и задачу.')
    return {'policy': 'read-only' if mode == 6 else 'task',
            'topics': {n: r['title'] for n, r in allowed.items()},
            'guides': [allowed[n] for n in dict.fromkeys(ids)]}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify():
    meta = load('manifest.json')
    rows = topics()
    if [r['id'] for r in rows] != list(range(11, 36)):
        raise ValueError('Нарушен порядок тем')
    if digest(PACK.read_bytes()) != meta['sha256']:
        raise ValueError('SHA-256 архива не совпадает')
    with zipfile.ZipFile(PACK) as z:
        expected = meta['files']
        if sorted(z.namelist()) != sorted(expected):
            raise ValueError('Состав архива изменён')
        for path, h in expected.items():
            if digest(z.read(path)) != h:
                raise ValueError(path)
        for r in rows:
            if r['path'] != f"{r['plugin']}/skills/{r['slug']}/SKILL.md":
                raise ValueError(r['slug'])
            z.read(r['path']).decode('utf8')
    return {'commit': meta['commit'], 'topics': len(rows), 'files': len(expected),
            'versions': meta['versions'], 'sha256': meta['sha256']}


def read(number, relative='SKILL.md', listing=False):
    row = next(r for r in topics() if r['id'] == number)
    if not PACK.is_file():
        # The package leaves the third-party text out. Studio's own instructions and the pinned source remain.
        meta = load('manifest.json')
        return f"# {row['title']}\n\ndescription: {row['work']}\n\ncheck: {row['check']}\n\nFull guide: {meta['source']}{row['path']}"
    folder = posixpath.dirname(row['path'])
    path = posixpath.normpath(posixpath.join(folder, relative))
    with zipfile.ZipFile(PACK) as z:
        if listing:
            return '\n'.join(posixpath.relpath(p, folder) for p in sorted(z.namelist())
                             if p.startswith(folder + '/') or
                             (p.startswith(row['plugin'] + '/') and '/skills/' not in p))
        if not path.startswith(row['plugin'] + '/') or not path.endswith(('.md', '.txt', '.json', '.yaml')):
            raise ValueError('Только текстовые материалы выбранного пакета')
        if path not in z.namelist() or ':' in relative or chr(92) in relative:
            raise ValueError('Документ отсутствует в выбранном пакете')
        raw = z.read(path)
        if digest(raw) != load('manifest.json')['files'][path]:
            raise ValueError('Контрольная сумма не совпадает')
        return raw.decode('utf8')


def compare(archive):
    """Report candidates in a downloaded official zip. Never extract or install."""
    verify()
    meta = load('manifest.json')
    with zipfile.ZipFile(archive) as z:
        revision = z.comment.decode('ascii')
        if not re.fullmatch('[0-9a-f]{40}', revision):
            raise ValueError('Нужен архив GitHub для SHA коммита')
        prefix = 'plugins-' + revision + '/plugins/'
        names = {p[len(prefix):]: p for p in z.namelist() if p.startswith(prefix) and not p.endswith('/')}
        if not names:
            raise ValueError('Неверный корень архива')
        def relevant(p):
            return p in meta['files'] or any(p.startswith(d) for d in meta['directories'])
        actual = {p: digest(z.read(key)) for p, key in names.items() if relevant(p)}
        before = meta['files']
        return {'installed': meta['commit'], 'candidate': revision,
                'changed': sorted(p for p in actual.keys() & before.keys() if before[p] != actual[p]),
                'added': sorted(actual.keys() - before.keys()), 'missing': sorted(before.keys() - actual.keys())}


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf8')
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('verify')
    sub.add_parser('compare').add_argument('archive', type=Path)
    show = sub.add_parser('show')
    show.add_argument('id', type=int, choices=range(11, 36))
    opts = show.add_mutually_exclusive_group()
    opts.add_argument('--file', default='SKILL.md')
    opts.add_argument('--list', action='store_true')
    args = parser.parse_args()
    if args.action == 'show':
        print(read(args.id, args.file, args.list))
    else:
        print(json.dumps(verify() if args.action == 'verify' else compare(args.archive), ensure_ascii=False))

