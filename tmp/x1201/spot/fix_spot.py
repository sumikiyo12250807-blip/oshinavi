# -*- coding: utf-8 -*-
# 12/1 抜き打ちの直し（鍵の中・1行ずつ JSON の行で書き戻し）
#  54239・54240 アンセットシス：出演者「176」（e+ のアーティストのリンクの名前）→ 出演欄の「アンセットシス」に。
#    山中惇史・高橋優介は、このあと tools/fix_cast_missing.py --src tmp/x1201/spot/cast_fix.json --apply で足す
import io, os, json, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot1201'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    lines = h.split('\n')
    done = []
    for k, ln in enumerate(lines):
        if not (ln.startswith('{"id":54239,') or ln.startswith('{"id":54240,')):
            continue
        body = ln.rstrip('\r'); cr = ln[len(body):]; tail = ''
        if body.endswith(','):
            body, tail = body[:-1], ','
        e = json.loads(body)
        assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == body, e['id']
        assert e['artist'] == '176', e['artist']
        e['artist'] = 'アンセットシス'
        lines[k] = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr
        done.append(e['id'])
    assert sorted(done) == [54239, 54240], done
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    print('直した', done)
finally:
    os.remove(LK)
json.dump([{'id': 1614, 'names': ['鳥塚しげき', '植田芳暁', '島英二', '加瀬友貴', 'ミッキー吉野']},
           {'id': 54239, 'names': ['山中惇史', '高橋優介']},
           {'id': 54240, 'names': ['山中惇史', '高橋優介']}],
          io.open('tmp/x1201/spot/cast_fix.json', 'w', encoding='utf-8'), ensure_ascii=False)
