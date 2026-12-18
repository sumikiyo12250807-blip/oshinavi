# -*- coding: utf-8 -*-
# 12/18 すちこ「昨夜は何件集まった？」＝12/17 20:00〜12/18 10:10 の commit ごとに、カードの数・新着の数を数える
import subprocess, json, re, sys, io
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi'
sys.path.insert(0, R + '/tools')
import compact_events as C
log = subprocess.run(['git', '-C', R, 'log', '--reverse', '--since=2026-12-17T20:00', '--until=2026-12-18T10:10',
                      '--format=%h\t%ad\t%s', '--date=format:%m/%d %H:%M', '--', 'index.html'],
                     capture_output=True, text=True, encoding='utf-8').stdout.strip().splitlines()
first = subprocess.run(['git', '-C', R, 'log', '-1', '--before=2026-12-17T20:00', '--format=%h', '--', 'index.html'],
                       capture_output=True, text=True).stdout.strip()
def counts(h):
    t = subprocess.run(['git', '-C', R, 'show', h + ':index.html'], capture_output=True).stdout.decode('utf-8', 'replace')
    E = C.load(t)
    return len(E), sum(1 for e in E if e.get('genre') == 'new'), {e['id'] for e in E}, E
n0, k0, ids0, _ = counts(first)
print('はじめ', first, 'カード', n0, '新着', k0)
prev = ids0
for line in log:
    h, d, s = line.split('\t', 2)
    n, k, ids, E = counts(h)
    add = ids - prev
    src = {}
    for e in E:
        if e['id'] in add:
            l = e.get('links') or {}
            v = [x for x in l if l.get(x) and x not in ('amazon',)] or ['?']
            src[v[0]] = src.get(v[0], 0) + 1
    print('%s %s カード%d 新着%d 増%d 減%d %s ｜%s' % (d, h, n, k, len(add), len(prev - ids), src, s[:70]))
    prev = ids
print('おわり カード', n, '新着', k, '差', n - n0, '全体で増えた', len(prev - ids0), '消えた', len(ids0 - prev))
