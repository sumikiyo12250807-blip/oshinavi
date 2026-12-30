# -*- coding: utf-8 -*-
# 夜通しの鎖が「受付ゼロ」の段を終えたら（＝rest30 all の読むだけの間に）merge70 --apply → 画面の番人・二重登録・記録に漏れた直しなしを見る → commit（push しない）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); return r.returncode, r.stdout + r.stderr
end = time.time() + 3 * 3600
while True:
    t = io.open('tmp/x1230/night_chain30.txt', encoding='utf-8').read()
    if 'rest30.py all 開始' in t: break
    if time.time() > end or t.rstrip().endswith('おわり'): sys.exit('待っても rest30 all が始まらない＝書いていない')
    time.sleep(15)
rc, o = run(['git', 'diff', '--stat', '--', 'index.html'])
if o.strip(): sys.exit('受付ゼロの段の直しが記録されていない＝寄せずに止めた\n' + o)
rc, o = run([sys.executable, '-X', 'utf8', 'tmp/x1230/merge70.py', '--apply'])
io.open('tmp/x1230/merge70_out.txt', 'w', encoding='utf-8').write(o)
m = re.search(r'書いた (\d+) → (\d+)', o)
if rc or not m: sys.exit('寄せる道具が止まった\n' + o[-800:])
n = int(m.group(1)) - int(m.group(2)); print(m.group(0))
rc, g = run(['node', 'tools/gate_badge_render.js']); print(g.strip())
if rc or g.count('描画失敗0') != 2: sys.exit('画面の番人が鳴った＝記録していない')
p = io.open('plan.md', encoding='utf-8', newline='').read(); k = p.index('\n') + 1
L = '- 🧩 ✅ 12/31 夜中 ツアーのカードと同じぴあのページだった1公演のカードを %d枚寄せた（merge70.py・枠／締切／印／行き先／会期／出演者／リンクの欄が全部ツアー側にある組だけ・logs/removed_2026-12-31.md）▶ 残した組とわけ＝tmp/x1230/merge70_out.txt（ぴあシート・貸切・出演者別・セット券・会場の一覧がないしまじろう309とプリキュア450・5169／53854／53855 は枠が違う・6993 ワハハは公演名が違う）\n' % n
io.open('plan.md', 'w', encoding='utf-8', newline='').write(p[:k] + L + p[k:])
b = io.open('tmp/x1230/msg_j.txt', encoding='utf-8').read().split('\n', 1)[1]
io.open('tmp/x1230/msg_r.txt', 'w', encoding='utf-8').write('12/31 夜中（commit だけ・公開は昼の push）：ツアーのカードと同じぴあのページだった1公演のカード %d枚をツアーのカードに寄せた\n' % n + b)
rc, o = run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', 'tmp/x1230/msg_r.txt', 'logs/removed_2026-12-31.md', 'tmp/x1230/merge70.py', 'tmp/x1230/merge70_go.py', 'tmp/x1230/pair70.py', 'tmp/x1230/merge70_out.txt'])
print('記録 rc', rc, run(['git', 'log', '-1', '--format=%h %s'])[1].strip())
