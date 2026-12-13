# -*- coding: utf-8 -*-
# 55009 朗読劇「ラストダンスは私に」：売り場（e+）にも公式にも無い「抽選PG先行 12/11 12:00〜12/15」の枠を外す
#  公式 https://k-rose.co.jp/news/info/2319/ の受付＝キャスト先行・PG先行（抽選 12/9〜12/12）・先着先行（12/16〜1/2）・一般（1/6〜）だけ
import io, json, os, time, re
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ld'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
log = []
try:
    raw = io.open('index.html', encoding='utf-8', newline='').read()
    lines = raw.split('\n')
    for i, l in enumerate(lines):
        m = re.match(r'\s*\{"id":\s*(\d+),', l)
        if not m or int(m.group(1)) != 55009:
            continue
        cr = l.endswith('\r')
        body = l[:-1] if cr else l
        e = json.loads(body.strip().rstrip(','))
        assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == body.strip().rstrip(','), '書き戻すと形が変わる＝書かない'
        T = e['tickets']
        bad = [t for t in T if t.get('startDate') == '2026-12-11' and '抽選PG先行' in (t.get('type') or '')]
        assert len(bad) == 9, len(bad)   # 9回（朗読劇7＋歌謡ショー2）
        e['tickets'] = [t for t in T if t not in bad]
        for t in bad:
            log.append('外した %s〜%s %s' % (t.get('startDate'), t.get('date'), t.get('type')))
        nb = l[:len(l) - len(l.lstrip())]
        s = json.dumps(e, ensure_ascii=False, separators=(',', ':'))
        tail = ',' if body.rstrip().endswith(',') else ''
        lines[i] = nb + s + tail + ('\r' if cr else '')
        log.append('55009 枠 %d → %d' % (len(T), len(e['tickets'])))
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
finally:
    os.remove(LK)
io.open('tmp/x1213/fix_ld.txt', 'w', encoding='utf-8').write('\n'.join(log))
print(len(log))
