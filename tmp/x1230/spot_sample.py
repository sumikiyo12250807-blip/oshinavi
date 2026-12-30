# 12/28 抜き打ち：振り分け済み・買える枠ありからランダム30件（seed 12302026）→ ぴあを含む分は sample_pia.json、残りを2組に
import io, json, os, random, sys
R = 'C:/Users/user/oshinavi/'; sys.path.insert(0, R + 'tools')
import compact_events as C
T = '2026-12-30'; D = R + 'tmp/x1230/spot/'; os.makedirs(D, exist_ok=True)
E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
NG = ('zaiko.io', 'livepocket', 'l-tike.com', 'spwn.jp', 'confetti-web', 'jleague-ticket', 'cnplayguide')
urls = lambda e: ' '.join(t.get('url') or '' for t in e.get('tickets') or []) + ' ' + ' '.join(str(v) for v in (e.get('links') or {}).values())
pool = [e for e in E if e.get('genre') != 'new' and (e.get('date') or '') >= T
        and any((t.get('date') or '') >= T and not t.get('soldout') for t in e.get('tickets') or []) and not any(n in urls(e) for n in NG)]
random.seed(12302026); pick = random.sample(pool, 30)
KEEP = ('id', 'artist', 'name', 'date', 'dateLabel', 'venue', 'prefecture', 'genre', '_extraGenres', 'links', 'tickets')
cut = lambda es: [{k: e.get(k) for k in KEEP if k in e} for e in es]
pia = [e for e in pick if 'pia.jp' in urls(e)]; oth = sorted((e for e in pick if e not in pia), key=lambda e: urls(e))
for n, es in (('1', oth[0::2]), ('2', oth[1::2]), ('pia', pia)):
    json.dump(cut(es), io.open(D + 'sample_%s.json' % n, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(n, len(es))
io.open(D + 'ids.txt', 'w', encoding='utf-8').write('母数 %d\n' % len(pool) + '\n'.join('%s %s ｜ %s' % (e['id'], e['name'], ' '.join(sorted({u.split('/')[2] for u in urls(e).split() if u.startswith('http')}))) for e in pick))
s = io.open(R + 'tmp/x1229/spot/brief.md', encoding='utf-8').read().replace('x1229', 'x1230').replace('12/29', '12/30').split('\n- 🚨 ぴあ（pia.jp）のページは開かない')[0].replace('（15件）', '（件数はファイルどおり）')
s = '\n'.join(l for l in s.splitlines() if 'ぴあは2つの係で' not in l) + '\n- 🚨 ぴあ（pia.jp）のページは開かない。別の道具が読んでいる最中。\n- 13:28 までに報告する。間に合わない分は「まだ見ていない」と id を書く。見ていないものを ✅ にしない。\n'
io.open(D + 'brief.md', 'w', encoding='utf-8').write(s); print('母数', len(pool)); print(io.open(D + 'ids.txt', encoding='utf-8').read())
