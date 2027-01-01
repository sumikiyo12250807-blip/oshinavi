# -*- coding: utf-8 -*-
"""X の投稿に書く「その人のページ」のリンクを出す（2027-01-01 すちこ「3つないで」）。
使い方: python tools/x_artist_link.py 見取り図 きのホ。      → 名前ごとに oshinavi.jp/artist/<番号>.html（受付中のページがある時だけ）
        python tools/x_artist_link.py --check tmp/xMMDD/x/post/mat01.txt …  → 文の中の artist リンクが全部、受付中のページか（違えば exit 1）
リンクは半角英数だけ＝X が必ずリンクと認める（?q= の日本語は途中で切れた・9/17）。"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
import build_artist_pages as B


def live():
    s = open('sitemap.xml', encoding='utf-8').read()
    return set(re.findall(r'/artist/(\d+)\.html</loc><lastmod>[^<]*</lastmod><changefreq>daily', s))


def main(a):
    L = live(); bad = 0
    if a and a[0] == '--check':
        for f in a[1:]:
            for n in re.findall(r'oshinavi\.jp/artist/(\d+)\.html', open(f, encoding='utf-8').read()):
                h1 = re.search(r'<h1>(.*?) のチケット', open(f'artist/{n}.html', encoding='utf-8').read())[1] if os.path.exists(f'artist/{n}.html') else 'ページがない'
                ok = n in L; bad += not ok; print('OK' if ok else 'NG', f, n, h1)
    else:
        reg = json.load(open('tools/artist_pages.json', encoding='utf-8'))
        for nm in a:
            n = str(reg.get(B.norm(nm), '')); ok = n in L; bad += not ok
            print(nm, '→', f'oshinavi.jp/artist/{n}.html' if ok else '受付中のページがない＝つながない（素の oshinavi.jp のまま）')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
