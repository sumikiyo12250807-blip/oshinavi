# -*- coding: utf-8 -*-
# 直した2つの条件を、画面のプログラムから切り出して試す＋ node --check
import io, re, subprocess, os
R = 'C:/Users/user/oshinavi/'
s = io.open(R + 'index.html', encoding='utf-8').read()
o = io.open(R + 'tmp/x1214/spot/test_render_end.txt', 'w', encoding='utf-8')
sc = [m.group(1) for m in re.finditer(r'<script>(.*?)</script>', s, re.S) if 'function renderCard' in m.group(1)]
p = 'C:/Users/user/AppData/Local/Temp/claude/s/691218962509/scratchpad/rc_check.js'
os.makedirs(os.path.dirname(p), exist_ok=True)
io.open(p, 'w', encoding='utf-8').write(sc[0])
r = subprocess.run(['node', '--check', p], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('node --check rc=%s %s\n' % (r.returncode, r.stderr[-500:]))
i = s.index('if ((!t.startDate || parseDateStr(t.startDate) <= today) && parseDateStr(t.date) < today && !(t.startDate')
j = s.index('// 表示ルール:', i)
blk = s[i:j]
js = r'''
function parseDateStr(x){ const [y,m,d]=x.split("-").map(Number); return new Date(y,m-1,d); }
const today = new Date(); today.setHours(0,0,0,0);
const now = new Date();
const ymd = d => `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,"0")}-${String(d.getDate()).padStart(2,"0")}`;
const todayStr = ymd(today);
const y1 = new Date(today); y1.setDate(y1.getDate()-1);
const y1s = ymd(y1);
const md = d => `${d.getMonth()+1}/${d.getDate()}`;
function f(t) {
  const _tail = (t.type||"").replace(/^.*[）)]/, '');
  const _endTm = _tail.match(/〜\s*(?:R\d+年\s*)?\d{1,2}\/\d{1,2}\s*(\d{1,2}:\d{2})/);
  BLK
  return "出す";
}
const cases = [
 ["昨日だけの投票（〜23:59）", {type:`【x】投票ページ（東京 12/31公演）〜${md(y1)} 23:59`, date: y1s, startDate: y1s}, ""],
 ["今日だけの投票（〜23:59）", {type:`【x】投票ページ（東京 12/31公演）〜${md(today)} 23:59`, date: todayStr, startDate: todayStr}, "出す"],
 ["今日だけ・朝1時で締切", {type:`当日（東京）〜${md(today)} 01:00`, date: todayStr, startDate: todayStr}, ""],
 ["昨日発売・締切まだ取れていない", {type:`一般発売（東京）${md(y1)} 10:00発売`, date: y1s, startDate: y1s}, "出す"],
 ["今朝1時で締切（前から売っている）", {type:`先行（東京）〜${md(today)} 01:00`, date: todayStr, startDate: y1s}, ""],
 ["予定枚数まで", {type:`先行〜${md(today)} 01:00`, date: todayStr, saleUntilSoldOut:true}, "出す"],
];
let ok = true;
for (const [n,t,w] of cases) { const g = f(t); console.log((g===w?"OK ":"NG ")+n+" → "+(g||"出さない")); ok = ok && g===w; }
console.log(ok ? "全部 OK" : "NG あり");
'''.replace('BLK', blk)
p2 = p.replace('rc_check.js', 'endtime_case.js')
io.open(p2, 'w', encoding='utf-8').write(js)
r = subprocess.run(['node', p2], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout + r.stderr[-800:])
o.close()
