"""parse_list.py の出力から「学会発表・講演等」のページ（content/talks/index.{ja,en}.md）を作る。

使い方: python3 -I gen_talks.py <parse_list.py の出力.json> <content/talks>
"""
import json
import os
import re
import sys

GROUPS = [
    (('その他', '招待講演'), '招待講演', 'Invited Talks'),
    (('国際会議発表', None), '国際会議発表', 'International Conference Presentations'),
    (('その他', '国内学会発表'), '国内学会発表', 'Domestic Conference Presentations'),
    (('原著論文', '査読なし'), '論文（査読なし）', 'Non-Peer-Reviewed Articles'),
    (('原著論文', '寄稿'), '寄稿', 'Contributed Articles'),
]


def q(s):
    return json.dumps(s, ensure_ascii=False)


def norm_authors(t):
    # 最初の引用符より前（著者部分）だけ、頭文字とカンマの空白を揃える
    m = re.search(r'["“]', t)
    if not m:
        return t
    head = re.sub(r'\b([A-Z])\.\s*(?=[A-Z])', r'\1. ', t[:m.start()])
    head = re.sub(r'\s+,', ',', head)
    head = re.sub(r',(?=\S)', ', ', head)
    return head + t[m.start():]


def clean(t):
    t = norm_authors(t)
    t = re.sub(r'\s*\[出典:[^\]]*\]', '', t)
    return re.sub(r'\s*※.*$', '', t).strip()


def main():
    items = json.load(open(sys.argv[1], encoding='utf-8'))
    outdir = sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    for lang in ('ja', 'en'):
        title = '学会発表・講演等' if lang == 'ja' else 'Presentations and Talks'
        lines = ['---', f'title: {q(title)}', 'type: landing', '', 'sections:']
        for n, (key, ja, en) in enumerate(GROUPS):
            rows = [clean(i['text']) for i in items if (i['sec'], i['sub']) == key]
            label = f'{ja}（{len(rows)}件）' if lang == 'ja' else f'{en} ({len(rows)})'
            lines += ['  - block: cv', '    content:']
            if n == 0:
                lines.append(f'      heading: {q(title)}')
            lines += [f'      title: {q(label)}', '      kind: text', '      text: |']
            lines += ['        - ' + r for r in rows]
            if n == len(GROUPS) - 1:
                foot = ('査読付き論文・著書は「[研究業績](/publication/)」をご覧ください。' if lang == 'ja'
                        else 'Peer-reviewed papers and books are listed under [Publications](/en/publication/).')
                lines.append(f'      footer: {q(foot)}')
        lines += ['---', '']
        open(os.path.join(outdir, f'index.{lang}.md'), 'w', encoding='utf-8').write('\n'.join(lines))
    print('talks page written')


if __name__ == '__main__':
    main()
