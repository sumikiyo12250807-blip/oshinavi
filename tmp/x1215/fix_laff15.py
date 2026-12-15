# -*- coding: utf-8 -*-
# 59923 新春ラフフェス：同じ受付の重なり2組を畳む（ぴあ eventCd=2646166 の rlsCd 001/002/003 に1枚ずつ）
#  【〇】＝rlsCd=002 〜1/8・【◎】＝rlsCd=003 本日発売 〜1/8・一般発売 1/10〜1/11＝rlsCd=001 〜1/9
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
U = 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2646166&rlsCd='
o = io.open('tmp/x1215/fix_laff15.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_laff15'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    e = [x for x in E if x['id'] == 59923][0]
    T = e['tickets']
    def one(tp):
        r = [t for t in T if t['type'] == tp]
        assert len(r) == 1, tp
        return r[0]
    a = one('一般発売【〇】（大阪 R9年 1/10公演）〜1/8 23:59')
    b = one('一般発売【◎】（大阪 R9年 1/10公演）〜1/8 23:59')
    c = one('一般発売（大阪 R9年 1/10〜1/11公演）〜1/9 23:59')
    d1 = one('〇一般発売（大阪 R9年 1/10公演）〜1/8 23:59')
    d2 = one('一般発売（大阪 R9年 1/10公演）〜1/8 23:59')
    a.setdefault('url', U + '002'); a['url'] = a.get('url') or U + '002'
    b['url'] = b.get('url') or U + '003'; b['startDate'] = '2026-12-15'
    c['url'] = c.get('url') or U + '001'
    e['tickets'] = [t for t in T if t is not d1 and t is not d2]
    for t in e['tickets']:
        o.write('  %s | %s~%s | %s\n' % (t.get('type'), t.get('startDate'), t.get('date'), t.get('url')))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-200:] + '\n')
ok = '描画失敗0' in r.stdout
o.write('ok=%s\n' % ok)
o.close()
if ok:
    io.open('tmp/x1215/msg_laff15.txt', 'w', encoding='utf-8').write(
        '12/15 昼（昼の push に乗る）：59923 新春ラフフェスin森ノ宮2027 の受付の重なり2組を畳んだ（〇・◎ が2枚ずつ）＝ぴあの3つの受付（〇 〜1/8・◎ 本日発売 〜1/8・一般 〜1/9）に1枚ずつ・飛び先を入れた／描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4AFCysuLxkvmeZubGp\n')
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1215/msg_laff15.txt', 'index.html', 'tmp/x1215/fix_laff15.py', 'tmp/x1215/fix_laff15.txt']).returncode
    print('commit', rc)
else:
    print('stop')
