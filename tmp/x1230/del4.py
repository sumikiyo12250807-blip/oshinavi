# -*- coding: utf-8 -*-
# 公演名に改行があると期限切れの一覧の読み取りで落ちていた4枚を消す（両方の点検が「終わった」で一致）＋読み取りの穴をふさぐ
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x1230/'
IDS = {57877, 60717, 64301, 67412}
# ① 読み取りの穴：1件ずつに切ってから、見出し（改行を含んでよい）を読む
p = D + 'parse_expired.py'
s = io.open(p, encoding='utf-8').read()
old = "for m in re.finditer(r'^  id=(\\d+): (.*)\\[([^\\]]*)\\]\\s*$', txt, re.M):\n"
new = ("# 🆕12/30 公演名に改行がある分も読む（むげんこんぜ・Moonlight の4枚が消えずに残っていた）\n"
       "for m in filter(None, (re.match(r'  id=(\\d+): (.*)\\[([^\\]]*)\\]\\s*$', re.split(r'\\n     - |\\n\\n', c)[0], re.S) for c in re.split(r'(?m)^(?=  id=\\d+: )', txt))):\n")
if old in s:
    a0 = json.load(io.open(D + 'expired.json', encoding='utf-8'))
    s = s.replace(old, new); io.open(p, 'w', encoding='utf-8').write(s)
    subprocess.run([sys.executable, p], check=True)
    a1 = json.load(io.open(D + 'expired.json', encoding='utf-8'))
    f = lambda a: {i for v in a.values() for i in v}
    print('読めた件数', len(f(a0)), '→', len(f(a1)), '減った', sorted(f(a0) - f(a1)), '増えた', sorted(f(a1) - f(a0)))
a = json.load(io.open(D + 'expired.json', encoding='utf-8'))
mine = set(a['全販売終了, 開催終了#']) | set(a.get('del', []))
theirs = {int(x) for x in json.load(io.open(D + 'agent_del/result.json', encoding='utf-8'))['delete']}
assert IDS <= mine and IDS <= theirs, (IDS - mine, IDS - theirs)
# ② 4枚だけに絞って、いつもの削除の道具で消す
t = io.open(D + 'del_apply.py', encoding='utf-8').read()
t = t.replace('ids = mine & theirs', 'ids = %r' % IDS).replace('bak_1230_del', 'bak_1230_del4').replace("件が一致した分だけ。',", "件が一致した分のうち、公演名の改行で読み落としていた4枚。',")
io.open(D + 'del_apply4.py', 'w', encoding='utf-8').write(t)
r = subprocess.run([sys.executable, D + 'del_apply4.py', '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-200:], r.stderr[-800:])
if r.returncode:
    sys.exit(1)
g = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print('画面の番人', g.returncode, g.stdout.strip()[-250:])
if g.returncode or '\r\r\n' in io.open('index.html', encoding='utf-8', newline='').read():
    sys.exit(1)
io.open(D + 'msg_del4.txt', 'w', encoding='utf-8').write(
    '12/30 朝の便（commit だけ）：期限切れの削除の残り4枚（57877・60717・64301・67412）＝公演名に改行があると一覧の読み取りで落ちていた・parse_expired.py の穴をふさいだ\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_del4.txt', 'index.html', 'logs/removed_2026-12-30.md', p, D + 'del4.py', D + 'del_apply.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print('commit', c.returncode, c.stderr[-300:])
