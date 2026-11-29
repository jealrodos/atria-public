"""Refresh the static portfolio's catalog-backed sections; no external dependencies."""
import argparse
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'index.html'


def replace_section(page, name, content):
    start, end = f'<!-- {name}:START -->', f'<!-- {name}:END -->'
    pattern = re.escape(start) + r'.*?' + re.escape(end)
    if len(re.findall(pattern, page, flags=re.S)) != 1:
        raise ValueError(f'Expected exactly one {name} section')
    return re.sub(pattern, lambda _: f'{start}\n{content}\n{end}', page, flags=re.S)


def render(page):
    groups = json.loads((ROOT / 'data/services.json').read_text(encoding='utf-8'))['groups']
    total = sum(len(g['services']) for g in groups)
    metrics = [('1', 'Physical Linux host'), ('7.1 GiB', 'Usable memory'), (str(total), 'Logical service entries'), (str(len(groups)), 'Service domains')]
    content = '<div class="metrics">' + ''.join(f'<div class="metric"><strong>{escape(value)}</strong><span>{escape(label)}</span></div>' for value, label in metrics) + '</div>'
    page = replace_section(page, 'METRICS', content)
    segments = ''.join(f'<span style="flex:{len(g["services"])}" title="{escape(g["label"])}: {len(g["services"])}"></span>' for g in groups)
    blocks = []
    for group in groups:
        items = []
        for service in group['services']:
            items.append(f'<li><span class="runtime">{escape(service["runtime"])}</span><b>{escape(service["name"])}</b><small>{escape(" · ".join(service["components"]))}</small></li>')
        blocks.append(f'<details><summary>{escape(group["label"])}<span>{len(items)} entries</span></summary><ul>{"".join(items)}</ul></details>')
    return replace_section(page, 'CATALOG', f'<div class="bar-row" aria-hidden="true">{segments}</div>\n<div class="catalog">\n' + '\n'.join(blocks) + '\n</div>')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    original = PAGE.read_text(encoding='utf-8')
    updated = render(original)
    if args.check:
        if updated != original:
            raise SystemExit('Portfolio catalog is stale; run python tools/render_site.py')
        print('Portfolio catalog is current.')
    else:
        PAGE.write_text(updated, encoding='utf-8')


if __name__ == '__main__':
    main()
