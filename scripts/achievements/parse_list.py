"""研究業績リスト（Google Drive の Markdown）を区分ごとの JSON にする。

使い方: python3 -I parse_list.py <研究業績リスト.md> <出力.json>
"""
import json
import re
import sys
from collections import Counter


def parse(raw):
    # Google ドキュメントから書き出した Markdown のエスケープを外す
    txt = re.sub(r'\\([\\`*_{}\[\]()#+\-.!>|&])', r'\1', raw)
    sec = sub = None
    items = []
    for line in txt.split('\n'):
        s = line.strip()
        m = re.match(r'^【(.+)】', s)
        if m:
            sec, sub = m.group(1), None
            continue
        m = re.match(r'^\((.+)\)$', s)
        if m:
            sub = m.group(1).strip()
            continue
        if not s.startswith('- '):
            continue
        body = s[2:].strip()
        ym = re.search(r'\*\*\((\d{4})[年/]*\s*/?\s*(\d{1,2}|月不明)?', body)
        src = re.search(r'\[出典: ([^\]]+)\]', body)
        text = re.sub(r'\s*\*\*\(.*?\)\*\*.*$', '', body).replace('**', '').replace('*', '').strip()
        items.append(dict(
            sec=sec, sub=sub, text=text,
            year=ym.group(1) if ym else None,
            month=ym.group(2) if ym and ym.group(2) and ym.group(2).isdigit() else None,
            src=src.group(1) if src else None,
        ))
    return items


def main():
    items = parse(open(sys.argv[1], encoding='utf-8').read())
    json.dump(items, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for (sec, sub), n in Counter((i['sec'], i['sub']) for i in items).items():
        print(f'{sec} / {sub}: {n}')


if __name__ == '__main__':
    main()
