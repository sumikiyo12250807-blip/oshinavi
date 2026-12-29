import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
ev = json.load(io.open('C:/Users/user/oshinavi/tmp/x1229/kk_n/merged.json', encoding='utf-8'))
for kind in ('ok', 'maybe'):
    print('##', kind)
    for e in sorted(ev.values(), key=lambda e: e['start'] or ''):
        ok = any(m['kind'] == 'ok' for m in e['match'])
        if ok != (kind == 'ok'): continue
        ns = [m['name'] for m in e['match']]
        if kind == 'maybe' and max(map(len, ns)) < 3 and e.get('genre_big') not in ('音楽／舞台', 'エンタメ／ゲーム', 'アート／芸術', '趣味／ライフスタイル', '文学／書籍'): continue
        ds = [p['start'] for p in [e] + list(e.get('date_pages') or []) if p.get('start')]
        print(e['uid'][:8], max(ds) if ds else '-', e['title'][:58], '|', ','.join(ns)[:24], '|', (e.get('genre_small') or '')[:8], '|', (e.get('charge') or '')[:2], '|', (e.get('period_text') or '無')[-22:], '締' if e.get('page_closed') else '')
