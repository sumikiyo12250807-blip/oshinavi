# -*- coding: utf-8 -*-
# おっちゃんの抜き打ち（12/20 14:03 版）の直し＝係が売り場の生のページで 12/20 22:52〜23:00 に確かめた分だけ（verify.md）
#  36368 ISSHI- ACO FESTIVAL：立見席も TIGET で売切れ → [1] に売り切れの印
#  55045 山田和樹／バーミンガム市響（e+ ツアー）：6/28 の独奏 アリス=紗良・オット が出演の欄に無い → 足す
#  68810 HABESAKU：TIGET の受付終了 2/4 23:59 → [0] の締切を 2/4 23:59 に
#  66035 NMB48 塩月希依音生誕祭：FANY の一般は大人・小中高生とも予定数終了 → [3] に売り切れの印
#  21    ORANGE RANGE 大分 1/24：ぴあの注釈付き指定席が予定枚数終了（立見は販売中のまま）→ [11] に売り切れの印
import json, os, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ochan20'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)


def so(tk):
    tk['soldout'] = True
    tk['soldoutSince'] = '2026-12-20'


def f36368(e):
    tk = e['tickets'][1]; assert '立見席' in tk['type']; so(tk)


def f55045(e):
    a = e['artist']; assert 'オット' not in a and '／ヒラリー・ハーン' in a
    e['artist'] = a.replace('／ヒラリー・ハーン', '／アリス=紗良・オット／ヒラリー・ハーン', 1)


def f68810(e):
    tk = e['tickets'][0]; assert tk['type'].endswith('〜2/5')
    tk['type'] = tk['type'][:-len('〜2/5')] + '〜2/4 23:59'; tk['date'] = '2027-02-04'


def f66035(e):
    tk = e['tickets'][3]; assert tk['type'].startswith('一般発売'); so(tk)


def f21(e):
    tk = e['tickets'][11]; assert '注釈付き指定席' in tk['type'] and '大分' in tk['type']; so(tk)


FIX = {36368: f36368, 55045: f55045, 68810: f68810, 66035: f66035, 21: f21}
try:
    b = open('index.html', 'rb').read()
    s = b.decode('utf-8')
    lines = s.split('\n')
    done = []
    for k, ln in enumerate(lines):
        st = ln.lstrip()
        for i, fn in FIX.items():
            if st.startswith('{"id":%d,' % i):
                body = ln.rstrip('\r')
                tail = body[len(body.rstrip(',')):]
                core = body.rstrip(',')
                pre = core[:len(core) - len(core.lstrip())]
                raw = core.strip()
                e = json.loads(raw)
                assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == raw, 'round trip %d' % i
                fn(e)
                lines[k] = pre + json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + ('\r' if ln.endswith('\r') else '')
                done.append(i)
    assert sorted(done) == sorted(FIX), done
    t = '\n'.join(lines)
    j = t.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(t[j:])
    open('index.html', 'wb').write(t.encode('utf-8'))
    print(done, len(E), 'CRLF' if b.count(b'\r\n') == t.encode('utf-8').count(b'\r\n') else 'CRLF ずれ')
finally:
    os.remove(LK)
