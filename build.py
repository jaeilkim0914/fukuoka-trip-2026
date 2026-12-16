#!/usr/bin/env python3
"""Build index.html from index.template.html + data.json.

index.template.html holds `const DATA = __DATA__;`; this script drops data.json in
that spot so index.html is a single self-contained file (works offline, GitHub Pages ready).

    python3 build.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, 'data.json'), encoding='utf-8') as f:
        data = json.load(f)
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    if '</script' in payload.lower():
        raise SystemExit('data.json contains </script> — cannot inline safely')
    with open(os.path.join(HERE, 'index.template.html'), encoding='utf-8') as f:
        tpl = f.read()
    if '__DATA__' not in tpl:
        raise SystemExit('index.template.html has no __DATA__ placeholder')
    html = tpl.replace('__DATA__', payload, 1)
    out = os.path.join(HERE, 'index.html')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote index.html', os.path.getsize(out), 'bytes · places',
          len(data['places']), '· days', len(data['days']),
          '· items', sum(len(d['items']) for d in data['days']))


if __name__ == '__main__':
    main()
