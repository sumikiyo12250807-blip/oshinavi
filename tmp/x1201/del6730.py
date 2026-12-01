# -*- coding: utf-8 -*-
# 6730「ふたりの巨匠 色彩のハーモニー」（12/6 ベルサール虎ノ門 昼公演・ぴあ 2634881）を外す
#   根拠＝ぴあの公演ページ「この公演は中止になりました」（12/1 夜に確かめた）・主催の一覧からも昼公演が消え夜公演だけ受付中
#   きっかけ＝11/30 のお問い合わせ（主催の方から「中止のため取り下げを」）。夜公演 6727（ぴあ 2634883）は開催＝触らない
#   鍵の中で1行だけ外す → logs/removed に直URL → HEAD比べ（6730 だけ消える）・画面の番人・CRCRLF → commit
import io, os, json, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
LK = 'tmp/x1112/index.lock'
D = 'tmp/x1201/'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'del6730'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    lines = io.open('index.html', encoding='utf-8', newline='').read().split('\n')
    hit = [k for k, l in enumerate(lines) if l.startswith('{"id":6730,')]
    assert len(hit) == 1, hit
    e = json.loads(lines[hit[0]].rstrip('\r').rstrip(','))
    assert e['name'] == 'ふたりの巨匠 色彩のハーモニー' and '2634881' in (e['links'].get('pia') or ''), e['name']
    del lines[hit[0]]
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
finally:
    os.remove(LK)
lg = 'logs/removed_2026-12-01.md'
io.open(lg, 'a', encoding='utf-8').write('- id=6730 ふたりの巨匠 色彩のハーモニー ／ David Lively／Wilfried Strehle（公演 2026-12-06 ベルサール虎ノ門 昼）＝公演中止（ぴあの公演ページ「この公演は中止になりました」・主催からのお問い合わせ 11/30）\n  - https://t.pia.jp/pia/event/event.do?eventCd=2634881\n')
log = io.open(D + 'del6730.txt', 'w', encoding='utf-8')
r1 = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
r2 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
h = io.open('index.html', encoding='utf-8', newline='').read()
log.write(r1.stdout[-1500:] + '\n' + r2.stdout[-600:] + '\nCRCRLF %d\n' % h.count('\r\r\n'))
ok = '描画失敗0' in r2.stdout and h.count('\r\r\n') == 0
if ok:
    io.open(D + 'msg_del6730.txt', 'w', encoding='utf-8').write(
        '12/1 夜（commit だけ・夜の push で公開）：6730「ふたりの巨匠 色彩のハーモニー」（12/6 ベルサール虎ノ門 昼）を外した＝公演中止\n'
        '- ぴあ 2634881 の公演ページ「この公演は中止になりました」・主催の一覧も昼公演が消え夜公演だけ受付中（主催からのお問い合わせ 11/30 がきっかけ）\n'
        '- 同じ日の夜公演 6727「珠玉のモーツァルト その先へ」（ぴあ 2634883）は開催＝そのまま／logs/removed_2026-12-01.md に直URL\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_del6730.txt', D + 'del6730.py', D + 'del6730.txt', D + 'peek_lively.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('commit rc %d\n' % c.returncode)
log.close()
print('ok' if ok else 'stop')
