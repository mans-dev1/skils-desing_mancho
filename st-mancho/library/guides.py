"""Studio topic policies. All decisions work offline."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parent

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
    if mode == 6:
        allowed = {n: {k:v for k,v in item.items() if k != "work"} for n,item in allowed.items()}
    return {'policy': 'read-only' if mode == 6 else 'task',
            'topics': {n: r['title'] for n, r in allowed.items()},
            'guides': [allowed[n] for n in dict.fromkeys(ids)]}
