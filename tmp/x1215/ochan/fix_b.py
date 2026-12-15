# -*- coding: utf-8 -*-
# おっちゃんの抜き打ち 12/15 の係 B の分を売り場どおりに（result_B.md の根拠）
#   68064 サツヨシ：出演の頭に「MC：」／690 手嶌葵：会場に 愛知県芸術劇場 コンサートホール・札幌コンサートホールKitara 大ホール
#   59923 ラフフェス：【〇】【◎】・印なしの枠に演目名と開演時刻／3475 キュウソ：出演を「キュウソネコカミ」だけ・富山 長野の枠に（ゲスト：MAYSON’s PARTY）・会場に2つ
import io, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan_fix_b'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(h)
    by = {e['id']: e for e in E}
    log = []
    e = by[68064]
    assert e['artist'].startswith('秘蔵・武蔵／')
    e['artist'] = 'MC：' + e['artist']; log.append('68064 artist MC：')
    e = by[690]
    v = e['venue']
    assert v.startswith('全国ツアー（') and v.endswith('）') and 'Kitara' not in v
    e['venue'] = v[:-1] + '／愛知県芸術劇場 コンサートホール／札幌コンサートホールKitara 大ホール）'; log.append('690 venue +2')
    e = by[59923]
    rep = {'一般発売【〇】（大阪 R9年 1/10公演）〜1/8 23:59': '一般発売【〇】テレビ業界へのアンチテーゼ(仮) 17:30開演（大阪 R9年 1/10公演）〜1/8 23:59',
           '一般発売【◎】（大阪 R9年 1/10公演）〜1/8 23:59': '一般発売【◎】新ギャグドラフト会議 ～福岡ソフトバンクホークス 野村勇選手編～ 19:45開演（大阪 R9年 1/10公演）〜1/8 23:59',
           '一般発売（大阪 R9年 1/10〜1/11公演）〜1/9 23:59': '一般発売 ほか4公演（1/10 11:00・14:00／1/11 11:00・18:00）（大阪 R9年 1/10〜1/11公演）〜1/9 23:59'}
    n = 0
    for t in e['tickets']:
        if t.get('type') in rep:
            t['type'] = rep[t['type']]; n += 1
    assert n == 3, n
    log.append('59923 type 3')
    e = by[3475]
    assert e['artist'] == 'キュウソネコカミ／MAYSON’s PARTY'
    e['artist'] = 'キュウソネコカミ'
    n = 0
    for t in e['tickets']:
        u = t.get('url') or ''
        if ('2641065' in u or '2641066' in u or 'P0030480' in u or 'P0030481' in u) and 'ゲスト' not in t.get('type', ''):
            t['type'] = re.sub(r'（(富山|長野) ', r'（ゲスト：MAYSON’s PARTY）（\1 ', t['type'], count=1); n += 1
    v = e['venue']
    assert v.endswith('）')
    e['venue'] = v[:-1] + '／Soul Power／長野CLUB JUNK BOX）'
    log.append('3475 artist・ゲスト %d枠・venue +2' % n)
    st, en, _ = C.locate(h)
    nl = '\r\n' if '\r\n' in h[:st] else '\n'
    s = h[:st] + C.dump(E, True, nl) + h[en:]
    assert len(C.load(s)) == len(E)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
    print('\n'.join(log))
finally:
    os.remove(LK)
