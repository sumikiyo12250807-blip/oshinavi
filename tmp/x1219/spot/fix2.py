# -*- coding: utf-8 -*-
# 12/19 抜き打ち 組2 の直し（係が売り場で確かめた事実＝result_2.md）
#  66192 TIGET：S・A とも受付終了 2026.12.19 23:59／戦闘力、たったの3。は12/18 出演取りやめ・七海 こなみが12/18 追加／王子ベースメントモンスター＝東京
#  53771 キャッツ福岡：4/2〜4/29・6/2〜6/27・7/3〜7/19 の枠は売り場ではぴあスペシャルシートS1席・4/2〜4/29 は予定枚数終了
#  59377 マンゲキ 1/3：売り場の出演者に田津原理音がいない
#  64757 冬が拡張する：売り場の出演者 坂本恵理、たっつん、南浦香純、義介
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_1219_fix2'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    T = '2026-12-19'
    n = 0
    e = by[66192]
    for t in e['tickets']:
        assert t['type'].endswith('発売〜12/20') and t['date'] == '2026-12-20', t['type']
        t['type'] = t['type'][:-len('〜12/20')] + '〜12/19 23:59'
        t['date'] = '2026-12-19'; n += 1
    a = e['artist'].split('／')
    assert '戦闘力、たったの3。' in a and '七海 こなみ' not in a
    a = [x for x in a if x != '戦闘力、たったの3。'] + ['七海 こなみ']
    e['artist'] = '／'.join(a); n += 1
    assert not e.get('prefecture')
    e['prefecture'] = '東京'; n += 1
    e = by[53771]
    S1 = '一般発売【ぴあスペシャルシートS1席】'
    for i, head in ((3, '（福岡 R9年 4/2〜4/29公演）'), (6, '（福岡 R9年 6/2〜6/27公演）'), (9, '（福岡 R9年 7/3〜7/19公演）')):
        t = e['tickets'][i]
        assert t['type'].startswith('一般発売' + head), t['type']
        t['type'] = S1 + t['type'][len('一般発売'):]; n += 1
    t = e['tickets'][3]
    t['soldout'] = True; t['soldoutSince'] = T; n += 1
    e = by[59377]
    a = e['artist'].split('／')
    assert '田津原理音' in a
    e['artist'] = '／'.join(x for x in a if x != '田津原理音'); n += 1
    e = by[64757]
    assert e['artist'] == 'ミムガム'
    e['artist'] = 'ミムガム／坂本恵理／たっつん／南浦香純／義介'; n += 1
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    new = text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:]
    io.open(p, 'w', encoding='utf-8', newline='').write(new)
finally:
    os.remove(LK)
io.open(R + 'tmp/x1219/spot/fix2.txt', 'w', encoding='utf-8').write('直した %d\n' % n)
print('直した', n)
