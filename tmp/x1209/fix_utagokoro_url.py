# -*- coding: utf-8 -*-
# 記事の独立FCで見つかった飛び先の無い枠：45417 歌心りえ 御園座・54908 埼玉 の一般発売にぴあの行の飛び先を入れる（鍵の中）→ 番人 → commit（鍵の外）
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
FIX = {45417: ('一般発売（愛知 R9年 2/13公演）', 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2640198&rlsCd=001'),
       54908: ('一般発売（埼玉 R9年 4/24公演）', 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2643829&rlsCd=001')}
o = io.open('tmp/x1209/fix_utagokoro_url.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_uta1209'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
n = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    assert text.count('\r\r\n') == 0
    E = C.load(text)
    by = {e['id']: e for e in E}
    for i, (pre, url) in FIX.items():
        hit = [t for t in by[i]['tickets'] if t['type'].startswith(pre) and not t.get('url')]
        o.write('id%d 当たり %d\n' % (i, len(hit)))
        if len(hit) == 1:
            hit[0]['url'] = url; n += 1
    if n == 2:
        s, end, _ = C.locate(text)
        text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
        assert text.count('\r\r\n') == 0
        io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-200:] + '\n')
ok = n == 2 and r.stdout.count('描画失敗0') >= 2
o.write('ok=%s\n' % ok)
o.close()
if ok:
    io.open('tmp/x1209/msg_fix_uta.txt', 'w', encoding='utf-8').write(
        '12/9 夕（commit だけ・夜の push に乗る）：記事の独立FCで見つかった飛び先の無い枠＝45417 歌心りえ 御園座 R9年 2/13・54908 埼玉 R9年 4/24 の一般発売にぴあの行の飛び先・描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1209/msg_fix_uta.txt', 'index.html', 'tmp/x1209/fix_utagokoro_url.py', 'tmp/x1209/fix_utagokoro_url.txt']).returncode
    io.open('tmp/x1209/fix_utagokoro_url.txt', 'a', encoding='utf-8').write('commit rc %d\n' % rc)
print(io.open('tmp/x1209/fix_utagokoro_url.txt', encoding='utf-8').read())
