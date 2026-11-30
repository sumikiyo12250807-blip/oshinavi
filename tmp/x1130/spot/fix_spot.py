# -*- coding: utf-8 -*-
# 11/30 抜き打ちの直し（鍵の中・1行ずつ JSON の行で書き戻し）
#  2168 This is LAST：福岡の抽選先行が 12:00 に始まった＝「11/30 12:00発売」→「〜12/23 23:59」／
#        ぴあに受付中で載っていない先行3つ（東京 プレイガイド先行一次 〜12/13・愛知 プレリザーブ 〜12/14・北海道 プレリザーブ 〜12/9）を足す
#  26894 尾崎亜美：ぴあ 7会場とも［共演］小原礼(ベース) / 是永巧一(ギター)
#  55409 濱田芳通&アントネッロ：e+ の出演＝濱田芳通・高本一郎・上羽剛史・中山美紀（ゲスト）
import io, os, json, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
B = 'https://t.pia.jp/pia/event/event.do?eventBundleCd=b2666138'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot30'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    lines = h.split('\n')
    done = []
    for k, ln in enumerate(lines):
        if not ln.startswith('{"id":'):
            continue
        body = ln.rstrip('\r'); cr = ln[len(body):]; tail = ''
        if body.endswith(','):
            body, tail = body[:-1], ','
        try:
            e = json.loads(body)
        except Exception:
            continue
        if e.get('id') not in (2168, 26894, 55409):
            continue
        assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == body, e['id']
        if e['id'] == 2168:
            ts = e['tickets']
            f = [t for t in ts if t['type'] == 'ぴあ抽選先行（福岡 R9年 3/26〜3/27公演）11/30 12:00発売']
            assert len(f) == 1 and f[0]['date'] == '2026-12-23'
            f[0]['type'] = 'ぴあ抽選先行（福岡 R9年 3/26〜3/27公演）〜12/23 23:59'
            have = {t['type'] for t in ts}
            for ty, d in (('プレリザーブ（北海道 R9年 4/11公演）〜12/9 23:59', '2026-12-09'),
                          ('プレイガイド先行一次（東京 R9年 3/5〜3/6公演）〜12/13 23:59', '2026-12-13'),
                          ('プレリザーブ（愛知 R9年 3/12〜3/13公演）〜12/14 23:59', '2026-12-14')):
                assert ty not in have
                ts.append({'type': ty, 'date': d, 'url': B})
        elif e['id'] == 26894:
            assert e['artist'] == '尾崎亜美'
            e['artist'] = '尾崎亜美／小原礼(ベース)／是永巧一(ギター)'
        elif e['id'] == 55409:
            assert e['artist'] == 'アントネッロ'
            e['artist'] = '濱田芳通／アントネッロ／高本一郎／上羽剛史／中山美紀'
        lines[k] = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr
        done.append(e['id'])
    assert sorted(done) == [2168, 26894, 55409], done
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    print('直した', done)
finally:
    os.remove(LK)
