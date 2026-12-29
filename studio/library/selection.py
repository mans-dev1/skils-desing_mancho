"""Read small, versioned UI playbooks. Selecting one never installs or executes code."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def specs():
    return json.loads((ROOT / 'ui.json').read_text('utf8'))


def select_ui(mode, requested=(), phrase=''):
    """Explicit IDs take priority over suggestions. Keep maintenance operations isolated."""
    index = {item['id']: item for item in specs()}
    selected = dict.fromkeys(requested)
    for marker in re.findall(r'\[(\d{2})\]', phrase):
        number = int(marker)
        if 11 <= number <= 35:
            continue
        if number not in index:
            raise ValueError('Unknown topic. Use 11–35 for a guide or 36–43 for a UI category.')
        selected[number] = None
    if set(selected).difference(index):
        raise ValueError('Unknown UI category')
    if mode in (7, 10):
        if selected:
            raise ValueError('Maintenance and restore do not accept UI tasks')
        return []
    explicit = bool(selected)
    if not selected:
        text = ' '.join(phrase.casefold().split())
        for number, spec in index.items():
            names = [spec['name'], *spec['aliases']]
            if any(re.search(r'(?<![\w-])'+re.escape(s.casefold())+r'(?![\w-])', text) for s in names):
                selected[number] = None
    result = []
    for number in selected:
        entry = index[number]
        item = {k:entry[k] for k in ('id', 'name', 'platform', 'repo', 'when', 'check')}
        item['selection'] = 'requested' if explicit else 'suggestion'
        if mode != 6:
            item['work'] = entry['work']
        if entry.get('caution'):
            item['caution'] = entry['caution']
        result.append(item)
    return result


def menu():
    return {s['id']:s['title']+' · '+s['name'] for s in specs()}

