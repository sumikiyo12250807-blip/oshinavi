# -*- coding: utf-8 -*-
# 12/17 抜き打ち組2の 🟠3件を売り場どおりに直す（鍵の中）→ 画面の番人・HEAD比べ → commit
#  64344 MindbloW 大阪＝会場 大阪梅田 am HALL（大阪市北区）＝県 大阪
#  63864 広島ドラゴンフライズ PV＝会場 ASPIRE（広島市中区新天地）＝県 広島（「千葉」は相手の千葉ジェッツから取られていた）・受付名の（千葉 → （広島
#  57610 Maki＝売り場の出演に FIVE STATE DRIVE・ハク。・時速36km・THE BOYS&GIRLS（カードに無い）
import io, os, sys, time, subprocess, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
out = io.open('tmp/x1217/spot/fix2.txt', 'w', encoding='utf-8')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fix2'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    for e in E:
        pk = [k for k in e if 'pref' in k.lower()]
        if e['id'] == 64344:
            out.write('64344 県の欄 %s\n' % {k: e[k] for k in pk})
            for k in pk:
                if not e[k]:
                    e[k] = '大阪'
            if not pk:
                e['prefecture'] = '大阪'
        elif e['id'] == 63864:
            out.write('63864 県の欄 %s\n' % {k: e[k] for k in pk})
            for k in pk:
                if e[k] in (None, '', '千葉'):
                    e[k] = '広島'
            if not pk:
                e['prefecture'] = '広島'
            for t in e.get('tickets', []):
                t['type'] = t['type'].replace('（千葉 ', '（広島 ')
            for k in ('dateText', 'dateLabel'):
                if isinstance(e.get(k), str):
                    e[k] = e[k].replace('千葉', '広島')
        elif e['id'] == 57610:
            a = e.get('artist') or ''
            add = [x for x in ('FIVE STATE DRIVE', 'ハク。', '時速36km', 'THE BOYS&GIRLS') if x not in a]
            e['artist'] = '／'.join([a] + add) if a else '／'.join(add)
            out.write('57610 出演者 %s\n' % e['artist'])
        if e['id'] in (64344, 63864):
            out.write('%d 直したあと %s\n' % (e['id'], json.dumps({k: e.get(k) for k in e if 'pref' in k.lower() or k in ('dateText',)}, ensure_ascii=False)))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r1 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
r2 = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
out.write('番人 %s %s\nHEAD比べ %s\n' % (ok, r1.stdout.strip()[-200:], r2.stdout.strip()[-200:]))
if ok:
    io.open('tmp/x1217/spot/msg_fix2.txt', 'w', encoding='utf-8').write(
        '12/17 抜き打ち（commit だけ・昼の push に乗せる）：組2の 🟠3件を売り場どおりに＝64344 MindbloW 大阪公演の県を大阪・63864 広島ドラゴンフライズ PV の県を広島（相手の千葉ジェッツの「千葉」が県に入っていた）・57610 Maki の出演者に対バン4組\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CZkkEtgxyNX1PUCG3\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1217/spot/msg_fix2.txt', 'index.html', 'tmp/x1217/spot/result_2.md', 'tmp/x1217/spot/fix2.py', 'tmp/x1217/spot/fix2.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('commit rc %d\n' % c.returncode)
out.close()
print('ok')
