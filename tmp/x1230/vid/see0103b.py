# -*- coding: utf-8 -*-
# 読むだけ：桂惣兵衛の保存ページ・浅倉大介のカードと売り場・お話の題材のかぶり
import glob, html, io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
sys.stdout.reconfigure(encoding='utf-8')
def flat(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', ' ', x, flags=re.S))))
raw = io.open('tmp/x1230/vid/ep55530.html', encoding='utf-8', errors='replace').read()
print('e+', flat(raw)[300:1900])
for m in list(re.finditer(r'当日券|uketsuke_start|202701030000|2027-01-03T00', raw))[:8]: print('  raw', raw[max(0, m.start()-120):m.end()+160].replace('\n', ' '))
by = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
for i in (73189, 73195, 74147):
    e = by[i]; u = next(v for v in e['links'].values() if v)
    print('##', i, {k: e.get(k) for k in ('name', 'artist', 'dateLabel', 'venue', 'prefecture')}, u)
    time.sleep(2)
    b = flat(subprocess.run(['curl', '-sL', '-m', '25', '-A', 'Mozilla/5.0', u], capture_output=True).stdout.decode('utf-8', 'replace'))
    print('   ', b[:1800])
for f in sorted(glob.glob('tmp/x12*/vid/story*.md') + glob.glob('tmp/x12*/vid/suno_*j.txt')):
    t = io.open(f, encoding='utf-8').read()
    h = [w for w in ('こたつ', 'コタツ', '羊', 'ひつじ', 'たこあげ', '凧') if w in t]
    if h: print('かぶり', f, h)
