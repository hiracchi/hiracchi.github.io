"""crossref.py の出力から、研究業績のページ（content/publication/<slug>/index.{ja,en}.md）を作る。

一覧ページ（_index.*.md）は残し、論文ごとのフォルダだけを作り直す。
使い方: python3 -I gen_publications.py <crossref.py の出力.json> <content/publication>
"""
import json
import os
import re
import shutil
import sys

# 出典ページへのリンクを張ってよいサイト（学会・出版社など）
OK_LINK = ('jstage.jst.go.jp', 'ieeexplore', 'springer.com', 'utp.or.jp', 'morikita.co.jp', 'bookpark.ne.jp',
           'hpci-office.jp', 'houden.org', 'jsst.jp/publication', 'ipsj-is.jp')

# 業績リスト側の誤記の修正
CORRECTIONS = {
    '31th JSST Annual Conference': '31st JSST Annual Conference',
}


def q(s):
    return json.dumps(s, ensure_ascii=False)


def fix(s):
    for a, b in CORRECTIONS.items():
        s = s.replace(a, b)
    return s


def norm_name(a):
    # 頭文字のピリオドの後にスペースを入れる（T.Hirano → T. Hirano）
    return re.sub(r'\b([A-Z])\.\s*(?=[A-Z])', r'\1. ', a).strip()


def split_authors(s):
    return [norm_name(a) for a in re.split(r'[,，]', s or '') if a.strip()]


def strip_year(v):
    # 末尾の「(2015).」「, 2023」などの年を外す
    return re.sub(r'(\s*\(\d{4}\)|,\s*\d{4})\.?\s*$', '', v).strip().rstrip(',').strip()


def venue(r, csl):
    cr = r.get('cr')
    if cr and cr.get('container-title') and csl != 'book':
        return dict(name=cr['container-title'][0], volume=cr.get('volume'), issue=cr.get('issue'),
                    pages=(cr.get('page') or cr.get('article-number') or '').replace('-', '–'))
    v = strip_year(fix(r['venue']))
    if csl not in ('book', 'report'):
        m = re.match(r'^(.*?),\s*(\d+)\s*,\s*([\d\-–]+)$', v)
        if m:
            return dict(name=m.group(1), volume=m.group(2), pages=m.group(3).replace('-', '–'))
    return dict(name=v)


def pub_type(r):
    if r['sec'] == '原著論文':
        return 'article-journal'
    if r['sec'] == '査読付きプロシーディングス':
        return 'paper-conference'
    if 'Springer' in r['venue']:
        return 'chapter'
    if '技術報告' in r['venue']:
        return 'report'
    return 'book'


def main():
    pubs = json.load(open(sys.argv[1], encoding='utf-8'))
    out = sys.argv[2]
    for name in os.listdir(out):
        if os.path.isdir(os.path.join(out, name)):
            shutil.rmtree(os.path.join(out, name))
    seen = set()
    for i, r in enumerate(pubs):
        csl = pub_type(r)
        prefix = {'原著論文': 'article', '査読付きプロシーディングス': 'proc'}.get(r['sec'], 'book')
        base = re.sub(r'[^a-z0-9]+', '-', (r['doi'] or '').split('/')[-1].lower()).strip('-') or f'{prefix}-{i:02d}'
        slug = f"{r['year']}-{base}"
        while slug in seen:
            slug += '-b'
        seen.add(slug)
        date = f"{r['year']}-{(r['month'] or '01').zfill(2)}-01"
        lines = ['---', f"title: {q(fix(r['title']))}", 'authors:']
        lines += [f'  - {q(a)}' for a in split_authors(r['authors'])]
        lines += [f'date: "{date}"', f'publishDate: "{date}"', f'publication_types: ["{csl}"]', 'publication:']
        lines += [f'  {k}: {q(v)}' for k, v in venue(r, csl).items() if v]
        if r['doi']:
            lines += ['hugoblox:', '  ids:', f"    doi: {q(r['doi'])}"]
        elif r.get('src') and any(d in r['src'] for d in OK_LINK):
            lines += ['links:', '  - type: site', f"    url: {q(r['src'])}"]
        lines += ['---', '']
        os.makedirs(os.path.join(out, slug))
        for lang in ('ja', 'en'):
            open(os.path.join(out, slug, f'index.{lang}.md'), 'w', encoding='utf-8').write('\n'.join(lines))
    print(len(pubs), 'publications')


if __name__ == '__main__':
    main()
