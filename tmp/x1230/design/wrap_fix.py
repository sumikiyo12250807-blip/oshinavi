# 12/30 20:58 すちこ「スマホで開くと無駄な黒い部分がある」＝絵の下の空き → 携帯の幅では文字を絵の下まで回りこませる
# apply_v2.py の CSS（元）に足してから回す → 大川興業のカードほかを 320・390 の幅で撮る
import io, os, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8'); os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1230/design/'
p = D + 'apply_v2.py'; s = io.open(p, encoding='utf-8', newline='').read()
a = '.card-body { padding:10px 8px 0 118px; } .card-body::before { left:8px; width:98px; height:84px; }'
b = ('.card-body { display:flow-root; padding:10px 8px 0; min-height:0; } .card-body::before { position:static; float:left; width:98px; height:84px; margin:2px 12px 6px 0; }'
     ' .event-info, .event-concert-date, .event-meta, .event-meta-item { display:block; } .ticket-section:empty { display:none; }')
if a in s:
    assert s.count(a) == 1
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
else:
    assert b in s
r = subprocess.run([sys.executable, '-X', 'utf8', p, '1230v2g'], capture_output=True, text=True, encoding='utf-8'); print(r.stdout[-300:], r.stderr[-600:])
assert r.returncode == 0
t = io.open(D + 'shot_v2.py', encoding='utf-8').read()
i = t.index("add(lambda e: e['id'] == 71665, 1)")
t = t[:i] + "add(lambda e: '大川興業のインデペンデンス' in e['name'], 1)\n" + t[i:]
i = t.index('with ThreadPoolExecutor(2)'); t = t[:i]
t = t.replace("'<script>setTimeout(", "'<script>0&&setTimeout(")
t += '''
sc = '<script>setTimeout(function(){document.querySelector(".event-card").scrollIntoView();scrollBy(0,-70);var w=innerWidth,o=[].filter.call(document.querySelectorAll(".event-card *"),function(x){return x.getBoundingClientRect().right>w+1}).length;document.title="x";},1500)</script>'
j = h.rindex('</body>'); io.open(D + 'wrap.html', 'w', encoding='utf-8', newline='').write(h[:j] + sc + h[j:])
with ThreadPoolExecutor(2) as ex:
    for x in ex.map(shot, [('w320', 'wrap.html', 320, 2400), ('w390', 'wrap.html', 390, 2400)]): print(x)
a = Image.open(D + 'v3_w320.png'); b = Image.open(D + 'v3_w390.png'); H = 1800
for k in range(2):
    c = Image.new('RGB', (a.width + b.width + 20, H), '#666'); c.paste(a.crop((0, k * H, a.width, (k + 1) * H)), (0, 0)); c.paste(b.crop((0, k * H, b.width, (k + 1) * H)), (a.width + 20, 0)); c.save(D + f'wrap_s{k}.png')
print([e['id'] for e in pick])
'''
io.open(D + 'shot_wrap.py', 'w', encoding='utf-8').write(t)
r = subprocess.run([sys.executable, '-X', 'utf8', D + 'shot_wrap.py'], capture_output=True, text=True, encoding='utf-8'); print(r.stdout[-500:], r.stderr[-800:])
