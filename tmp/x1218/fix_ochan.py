# -*- coding: utf-8 -*-
# 12/18 おっちゃんの抜き打ちを e+ の生のページで確かめて直す
#  44085 原田真二 大阪・55106 玉木優 大阪＝当日券価格の受付は 12/18 0:00〜12/18 18:00（e+）
#  55106 玉木優＝出演欄に共演（秋元孝介・読売日本交響楽団トロンボーンカルテット）を足す（e+ の出演欄）
import io, sys
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
p = R + 'index.html'
text = io.open(p, encoding='utf-8', newline='').read()
s, end, E = C.locate(text)
by = {e['id']: e for e in E}
for i, old, new in ((44085, '先着一般発売(当日券価格)（大阪 12/18 19:30公演）12/18 0:00発売', '先着一般発売(当日券価格)（大阪 12/18 19:30公演）〜12/18 18:00'),
                    (55106, '先着一般発売(当日券価格)（大阪 12/18 19:00公演）12/18 0:00発売', '先着一般発売(当日券価格)（大阪 12/18 19:00公演）〜12/18 18:00')):
    ts = [t for t in by[i]['tickets'] if t.get('type') == old]
    assert len(ts) == 1, i
    ts[0]['type'] = new
    ts[0]['date'] = '2026-12-18'
assert by[55106]['artist'] == '玉木優'
by[55106]['artist'] = '玉木優／秋元孝介／読売日本交響楽団トロンボーンカルテット'
nl = '\r\n' if '\r\n' in text[:s] else '\n'
io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
print('ok')
