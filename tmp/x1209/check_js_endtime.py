# -*- coding: utf-8 -*-
# index.html の renderCard を含む <script> を取り出して node --check（書きまちがいがないか）＋ 直した条件を今の時刻で試す
import io, re, subprocess, os
R = 'C:/Users/user/oshinavi/'
s = io.open(R + 'index.html', encoding='utf-8').read()
o = io.open(R + 'tmp/x1209/check_js_endtime.txt', 'w', encoding='utf-8')
sc = [m.group(1) for m in re.finditer(r'<script>(.*?)</script>', s, re.S) if 'function renderCard' in m.group(1)]
o.write('renderCard の script %d\n' % len(sc))
p = 'C:/Users/user/AppData/Local/Temp/claude/s/772519051538/scratchpad/rc_check.js'
os.makedirs(os.path.dirname(p), exist_ok=True)
io.open(p, 'w', encoding='utf-8').write(sc[0])
r = subprocess.run(['node', '--check', p], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('node --check rc=%s %s\n' % (r.returncode, r.stderr[-800:]))
# 直した条件だけを同じ書き方で試す
blk = s[s.index('🆕2026-12-09 すちこ「時刻まで確認して」'):]
blk = blk[blk.index('if (t.date === todayStr'):]
blk = blk[:blk.index('// 表示ルール:')]
js = r'''
const today = new Date(); today.setHours(0,0,0,0);
const now = new Date();
const todayStr = `${today.getFullYear()}-${String(today.getMonth()+1).padStart(2,"0")}-${String(today.getDate()).padStart(2,"0")}`;
const md = `${today.getMonth()+1}/${today.getDate()}`;
function f(t) {
  const _tail = (t.type||"").replace(/^.*[）)]/, '');
  const _endTm = _tail.match(/〜\s*(?:R\d+年\s*)?\d{1,2}\/\d{1,2}\s*(\d{1,2}:\d{2})/);
  BLK
  return "出す";
}
const cases = [
 ["今朝1時で締切", {type:`先行（東京）〜${md} 01:00`, date: todayStr}, ""],
 ["今夜23:59で締切", {type:`先行（東京）〜${md} 23:59`, date: todayStr}, "出す"],
 ["開演時刻だけ", {type:`一般発売（東京 ${md} 08:00公演）〜${md}`, date: todayStr}, "出す"],
 ["予定枚数まで", {type:`先行〜${md} 01:00`, date: todayStr, saleUntilSoldOut:true}, "出す"],
 ["発売日＝締切", {type:`一般発売 ${md} 01:00発売`, date: todayStr, startDate: todayStr}, "出す"],
];
let ok = true;
for (const [n,t,w] of cases) { const g = f(t); console.log((g===w?"OK ":"NG ")+n+" → "+(g||"出さない")); ok = ok && g===w; }
console.log(ok ? "全部 OK" : "NG あり");
'''.replace('BLK', blk)
p2 = p.replace('rc_check.js', 'endtime_case.js')
io.open(p2, 'w', encoding='utf-8').write(js)
r = subprocess.run(['node', p2], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout + r.stderr[-500:])
o.close()
