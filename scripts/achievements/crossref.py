"""査読付き論文・会議録・著書について、Crossref で DOI と書誌情報（誌名・巻・号・ページ）を補う。

DOI が書かれていない項目は、タイトルで検索して一致度が 0.92 以上のものだけを採用する。
使い方: python3 -I crossref.py <parse_list.py の出力.json> <出力.json>
"""
import difflib
import json
import re
import sys
import time
import urllib.parse
import urllib.request

UA = {'User-Agent': 'hiracchi.github.io achievements builder (mailto:hiracchi@users.noreply.github.com)'}
TARGET = lambda it: ((it['sec'] == '原著論文' and it['sub'] == '査読あり')
                     or it['sec'] in ('査読付きプロシーディングス', '著書'))


def get(url):
    for k in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)['message']
        except Exception:
            if k == 4:
                raise
            time.sleep(3 * (k + 1))


def norm(s):
    return re.sub(r'[^0-9a-z぀-ヿ一-鿿]', '', s.lower())


def find_doi(it):
    t = it['text']
    for pat in (r'doi\.org/(10\.\S+?)(?:[\s,]|$)', r'DOI:\s*(10\.\S+?)[\s,）)]', r'doi:(10\.\S+?)\.?(?:\s|$)'):
        m = re.search(pat, t)
        if m:
            return m.group(1).rstrip('.,')
    s = it.get('src') or ''
    m = re.search(r'(10\.\d{4,9}/[^\s?#]+)', s)
    if m:
        return m.group(1).rstrip('/')
    if 'nature.com/articles/' in s:
        return '10.1038/' + s.rsplit('/', 1)[1]
    return None


def main():
    out = []
    for it in json.load(open(sys.argv[1], encoding='utf-8')):
        if not TARGET(it) or it['text'].startswith('(Errata)'):
            continue
        m = re.match(r'^(.*?),?\s*["“](.+?)["”],?\s*(.*)$', it['text'])
        authors, title, venue = (m.group(1), m.group(2), m.group(3)) if m else (None, it['text'], '')
        doi, cr, how = find_doi(it), None, None
        try:
            if doi:
                cr, how = get('https://api.crossref.org/works/' + urllib.parse.quote(doi)), 'doi'
            else:
                q = urllib.parse.urlencode({'query.bibliographic': title, 'rows': 5})
                for c in get('https://api.crossref.org/works?' + q)['items']:
                    r = difflib.SequenceMatcher(None, norm((c.get('title') or [''])[0]), norm(title)).ratio()
                    if r >= 0.92:
                        cr, how, doi = c, f'search({r:.2f})', c['DOI']
                        break
        except Exception as e:
            how = f'error: {e}'
        rec = dict(it, authors=authors, title=title, venue=venue, doi=doi, how=how)
        if cr:
            rec['cr'] = {k: cr.get(k) for k in ('container-title', 'volume', 'issue', 'page', 'article-number')}
        out.append(rec)
        print(it['year'], how, doi, title[:60])
        time.sleep(1.0)
    json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
