# -*- coding: utf-8 -*-
# 鍵の中で fill_slot_pref --apply → 鍵を放してから plan.md を書いて commit
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fill_slot_pref'); os.close(fd); break
    except FileExistsError: time.sleep(10)
try:
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/fill_slot_pref.py', '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(r.returncode, r.stdout[-1500:], r.stderr[-500:])
finally:
    os.remove(LK)
if r.returncode: sys.exit(1)
p = 'plan.md'; x = io.open(p, encoding='utf-8', newline='').read()
a = '▶ 一致した分を tmp/x1226/ochan/fc_apply26.py の形で足して夜の push に'
assert x.count(a) == 1
x = x.replace(a, '✅ 足した＝新しいカード8枚 id73502〜73509＋72892 に安達祐人・WILD BLUE の先行とぴあプレリザーブ（夜の push で公開）。🚨TAGRIGHT の会員先行（tag-right.com）は公式の本文が読めず未確認＝入れていない')
io.open(p, 'w', encoding='utf-8', newline='').write(x)
m = 'tmp/x1227/ochan/commit_fc.txt'
io.open(m, 'w', encoding='utf-8').write('''12/27 昼（commit だけ・夜の push で公開）：ファンクラブ先行 8枚＝桐原美月 生誕祭・櫻井優衣 生誕祭・CANDY TUNE 4周年・ICEx・iiONDO・Lienel・M!LK 5大ドーム・FRUITS ZIPPER 5周年／FREQ.2027 に会員先行2つとプレリザーブ／新着の枠の県

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm49rD7q2gjXkwe7Vtd3
''')
c = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', m, 'tmp/x1227/ochan/fc_apply27.py', 'tmp/x1227/ochan/fc_read.md', 'tmp/x1227/ochan/pref_commit.py'])
print('commit.py', c.returncode, io.open('tmp/x1112/commit.txt', encoding='utf-8').read())
