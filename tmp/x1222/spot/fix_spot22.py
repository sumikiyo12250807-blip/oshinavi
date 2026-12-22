# -*- coding: utf-8 -*-
# 12/22 抜き打ちの直し（1回目＝確かめの済んだ分）
#  31194 9mm：栃木 1/23 の一般発売＝ぴあのまとめページ b2671174 で「予定枚数終了」（係の報告をあたしが生の文字で確かめた）→ 売り切れの印
#  60819 セツナフロート：県が空 → 東京（大塚Hearts+）
#  55886 京都市交響楽団：出演者に「京都市交響楽団」を足す（公演名＝オーケストラ）
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_1222'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
log = []
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    e = by[31194]
    T = [t for t in e['tickets'] if t['type'].startswith('一般発売（栃木 R9年 1/23公演）')]
    assert len(T) == 1 and not T[0].get('soldout'), T
    T[0]['soldout'] = True; T[0]['soldoutSince'] = '2026-12-22'
    log.append('31194 栃木 1/23 の一般発売に売り切れの印')
    e = by[60819]
    assert not (e.get('prefecture') or '').strip() and 'Hearts+' in e['venue'], e.get('venue')
    e['prefecture'] = '東京'
    log.append('60819 県 → 東京')
    e = by[55886]
    a = e['artist'].split('／')
    if '京都市交響楽団' not in a:
        e['artist'] = '／'.join(['京都市交響楽団'] + a)
    log.append('55886 出演者 → ' + e['artist'])
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
finally:
    os.remove(LK)
for f in ('raw_9mm.txt', 'raw_9mm.txt.html', 'raw_9mmb.txt', 'raw_9mmb.txt.html'):
    q = R + 'tmp/x1222/spot/' + f
    if os.path.exists(q):
        os.remove(q)
io.open(R + 'tmp/x1222/spot/fix_spot22.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('\n'.join(log))
