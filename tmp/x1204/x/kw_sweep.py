# -*- coding: utf-8 -*-
# 明日（12/5）発売の主役と大きい組をぴあで名前検索し、OSHINAVI に無い eventCd・12/4 の枠を拾う（読むだけ）→ kw_sweep.txt
# ぴあを叩くので、昼のヒール（heal_full）と昼の便（noon03 のぴあの見直し）が終わってから回す
import io, os, re, subprocess, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
KW = ['木村昴', 'さだまさし', '立川志らく', '千原ジュニア', '劇団四季', '野村萬斎', '市川團十郎', 'ラン・ラン', '島田秀平',
      '三山ひろし', '五木ひろし', '島津亜矢', '純烈', '中川晃教', '春風亭一之輔', '柳家喬太郎', '神田伯山', '和田唱', '金属バット', 'バッテリィズ']
idx = io.open('index.html', encoding='utf-8').read()
have = set(re.findall(r'eventCd=(\d+)', idx)) | set(re.findall(r'eventBundleCd=b?(\d+)', idx))
out = []
for k in KW:
    f = 'tmp/x1204/x/kw_%d.txt' % (abs(hash(k)) % 100000)
    subprocess.run([sys.executable, 'tools/pia_kw_search.py', k, '--out', f], capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    t = io.open(f, encoding='utf-8').read() if os.path.exists(f) else ''
    cds = set(re.findall(r'eventCd=(\d+)', t))
    miss = sorted(cds - have)
    lines = [l for l in t.splitlines() if '12/5' in l or '12月5日' in l]
    out.append('== %s: ぴあ %d 件・OSHINAVI に無い eventCd %d %s' % (k, len(cds), len(miss), miss[:12]))
    out += ['   ' + l[:170] for l in lines[:8]]
    for cd in miss[:12]:
        out += ['   無い ' + l[:170] for l in t.splitlines() if cd in l][:2]
    time.sleep(3)
io.open('tmp/x1204/x/kw_sweep.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('ok')
