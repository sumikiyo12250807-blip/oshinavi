# -*- coding: utf-8 -*-
# うたう生誕祭 541622：集めの道具が券種と受付期間をどう読むかを見る（書き込まない）
import io, json, sys, re, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import tiget_harvest as T
h = urllib.request.urlopen(urllib.request.Request('https://tiget.net/events/541622', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'replace')
ev = T.parse_event(h, '541622')
print(json.dumps({k: ev.get(k) for k in ('name', 'detail_date', 'programs', 'fc_only')}, ensure_ascii=False, indent=1)[:5000])
t = T.unesc(T.strip_tags(h))
for m in re.finditer(r'配信|2/5|02/05|23:59', t):
    print('…', t[max(0, m.start() - 60):m.end() + 60].replace('\n', ' '))
