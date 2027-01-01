# 1/5 の SNS の文の材料：歌に出る名前の 1/5 発売の枠・時刻の端・表紙の絵の候補。見るだけ
import io, json, sys, collections
R = 'C:/Users/user/oshinavi/'; sys.path.insert(0, R + 'tools')
import compact_events as C
from PIL import Image
by = {e['id']: e for e in C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())}
N = {'o': ['博多華丸', 'チュートリアル', 'フットボールアワー', 'バッテリィズ', 'スキンヘッドカメラ'], 'p': ['ASKA', 'ハンバートハンバート', '天野なつ', '長谷川萌美', 'カイジューバイミー', 'FES☆TIVE', 'MADAME EDWARDA']}
for k in 'op':
    d = json.load(io.open(R + 'tmp/video/matome0105%s/rows_pick.json' % k, encoding='utf-8')); rs = d['rows']
    print('#####', k, '行', len(rs), 'カード', sum(len(r['ids']) for r in rs), '時刻', collections.Counter(r['time'] for r in rs).most_common(30))
    ids = [i for r in rs for i in r['ids']]
    for n in N[k]:
        h = [by[i] for i in ids if i in by and n in '%s %s' % (by[i]['name'], by[i].get('artist'))]; print('--', n, len(h))
        for e in h[:5 if k == 'o' else 9]: print('   ', e['id'], e['name'][:60], '|', str(e.get('artist'))[:60], '|', e['dateLabel'][:30], '|', e['venue'][:40], '|', e['prefecture'][:20], [t['type'][:75] for t in e['tickets'] if t.get('startDate') == '2027-01-05'][:3])
L = ['o_s02_q', 'o_s04_q', 'o_s05_q', 'o_s08_q2', 'p_s01_q2', 'p_s05_q2', 'p_s07_q2', 'p_s08_q2']
S = Image.new('RGB', (4 * 460, 2 * 380))
for i, n in enumerate(L):
    im = Image.open(R + 'tmp/x0101/vid/pics/%s.png' % n).convert('RGB'); im.thumbnail((450, 370)); S.paste(im, (i % 4 * 460, i // 4 * 380))
S.save(R + 'tmp/x0101/vid/z_thumb.png')
