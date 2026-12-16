# -*- coding: utf-8 -*-
# 12/17 昼の照合用：枠0の番人の「1か月以上先で枠0」の id と、売り場ごとの内訳を残す（売り場は叩かない）
import io, json, os, re, subprocess, collections
os.chdir('C:/Users/user/oshinavi')
r = subprocess.run(['node', 'tools/check_zero_badge.js', '--ids'], capture_output=True, text=True, encoding='utf-8')
ids = [int(x) for x in re.findall(r'\d+', r.stdout)]
s = io.open('index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
by = {e['id']: e for e in E}
c = collections.Counter()
for k in ids:
    us = ' '.join(str(t.get('url') or '') for t in by[k].get('tickets', []))
    c['ぴあ' if 'pia.jp' in us else 'e+' if 'eplus' in us else 'リンクなし' if not us.strip() or us.strip() == 'None' else 'ほか'] += 1
io.open('tmp/x1216/zero_ids16.txt', 'w', encoding='utf-8').write(','.join(map(str, ids)) + '\n')
print(len(ids), dict(c))
