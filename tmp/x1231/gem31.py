# 12/31 Gemini の日替わり（VTuber）＝載っているか名前で探す（読むだけ）
import io, json, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
EV = C.load(io.open('index.html', encoding='utf-8', newline='').read())
for w in ('らでん', '東京国立博物館', 'α-liv|va-liv|ヴイアラ', 'SUPER EXPO', 'クインテ', 'VTuber|Vtuber'):
    h = [e for e in EV if re.search(w, json.dumps([e.get('name'), e.get('artist'), e.get('venue')], ensure_ascii=False), re.I)]; print('■', w, len(h))
    for e in h[:15]: print('  ', e['id'], e['genre'], e['name'][:60], '|', (e.get('artist') or '')[:40], '|', e.get('dateLabel') or e['date'], '|', e.get('venue'), '|', [(t.get('type'), (t.get('url') or '')[-60:]) for t in e['tickets']][:5])
