# -*- coding: utf-8 -*-
# 12/14 記事の一覧に検索窓（すちこ「いいわね　それでお願いします」）＝昼の push が済んでから鍵の中で pickup_list --apply → commit（公開は夜の push）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1214/pk_search/'
log = io.open(D + 'apply.txt', 'w', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
while not os.path.exists('tmp/x1214/push_noon14.done'):
    time.sleep(20)
W('昼の push 済み＝始める')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pk_search'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    r = subprocess.run([sys.executable, 'tools/pickup_list.py', '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('pickup_list --apply rc %d\n%s\n%s' % (r.returncode, r.stdout[-1500:], r.stderr[-800:]))
finally:
    os.remove(LK)
p = io.open('pickup/index.html', encoding='utf-8').read()
h = io.open('index.html', 'rb').read()
ok = r.returncode == 0 and 'id="pkSearch"' in p and b'\r\r\n' not in h
W('検索窓 %s・CRCRLF %s・ok=%s' % ('id="pkSearch"' in p, b'\r\r\n' in h, ok))
g = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
W('画面の番人 rc %d %s' % (g.returncode, g.stdout.strip()[-200:]))
if ok and g.returncode == 0:
    io.open(D + 'msg.txt', 'w', encoding='utf-8').write(
        '12/14 昼（commit だけ・夜の push で公開）：記事の一覧に「🔎 推しの名前で記事を探す」窓を付けた（すちこ「記事が増えて来たから、名前で検索できるようにして」「もうちょい目立つように　色をつけるとか」→「いいわね　それでお願いします」）＝一覧の文字で探す・全角半角／カタカナひらがな／大文字小文字／空白の揺れを拾う・ピンクの枠と色の箱\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm49SBWfPmVD99Nk2NmP\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg.txt', 'tools/pickup_list.py', 'pickup/index.html', 'index.html', 'tools/pickup_articles.json', D + 'apply.py', D + 'preview.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    W('commit rc %d %s' % (c.returncode, (c.stdout + c.stderr)[-200:]))
W('おわり')
