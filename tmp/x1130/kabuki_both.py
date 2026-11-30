# -*- coding: utf-8 -*-
# 11/30 すちこ「迷った時は両方」＝FANY でお笑いの札の歌舞伎（壽 初春歌舞伎特別公演）に舞台の「伝統」（dento）を足す（主の owarai はそのまま）
import io, os, sys, json, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
IDS = {56909, 56910, 56912, 56913, 56914, 56915, 56916, 56917, 56919, 56920, 56922, 56923, 56924, 56925, 56927,
       56928, 56930, 56931, 56932, 56933, 56935, 56936, 56937, 56938, 57147, 57148, 57149, 57150, 57152, 57153}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'kabuki'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    lines = h.split('\n')
    done = []
    for k, ln in enumerate(lines):
        if not ln.startswith('{"id":'):
            continue
        body = ln.rstrip('\r')
        cr = ln[len(body):]
        tail = ''
        if body.endswith(','):
            body, tail = body[:-1], ','
        try:
            e = json.loads(body)
        except Exception:
            continue
        if e.get('id') not in IDS:
            continue
        assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == body, '書き戻すと形が変わる id=%s' % e['id']
        assert e.get('genre') == 'owarai' and '歌舞伎' in e.get('name', ''), e['id']
        ex = list(e.get('extraGenres') or [])
        if 'dento' not in ex:
            ex.append('dento')
            e['extraGenres'] = ex
            lines[k] = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr
            done.append(e['id'])
    assert len(done) == len(IDS), ('足した数が合わない', len(done))
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    print('dento を足した', len(done), '件')
finally:
    os.remove(LK)
