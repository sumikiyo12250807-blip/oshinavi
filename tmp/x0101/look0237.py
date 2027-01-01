# -*- coding: utf-8 -*-
# 1/2 2:37 見回り：カード数・新着の数と、ラグタイム（52359）・26959 の枠を 前（167db9b4535d）と今で並べる（読むだけ）
import json, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')


def load(text):
    return json.loads(re.search(r'  const EVENTS = (\[.*?\]);', text, re.S).group(1))


old = load(subprocess.run(['git', 'show', '167db9b4535d:index.html'], capture_output=True).stdout.decode('utf-8'))
text = open('index.html', encoding='utf-8').read()
now = load(text)
oi = {e['id'] for e in old}
new = [e for e in now if e['id'] not in oi]
print('カード', len(old), '→', len(now), '／増えた', len(new), '／減った', len(oi - {e['id'] for e in now}))
m = re.search(r'NEW_ORDER\s*=\s*\[(.*?)\]', text, re.S)
print('新着（NEW_ORDER）', len(re.findall(r'\d+', m.group(1))) if m else '見つからない')
for lab, evs in (('前', old), ('今', now)):
    for e in evs:
        if e['id'] in (52359, 26959):
            print('==', lab, e['id'], e['name'])
            for t in e['tickets']:
                print('  ', json.dumps(t, ensure_ascii=False))
