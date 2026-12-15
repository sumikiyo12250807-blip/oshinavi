# -*- coding: utf-8 -*-
# おっちゃんが締切を確かめきれなかった13件のカードを探す
import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
KEYS = [('恐竜', '山形'), ('やしょめ寄席',), ('ねづっち', '昇也'), ('たい平', '三三', '二人会'), ('喜三郎', '宮治'), ('キープキャスト',),
        ('トライフープ', '東京ユナイテッド'), ('トライフープ', '福島'), ('三山ひろし', '鳥取'), ('九州新喜劇', '美祢'), ('MAX', '愛媛'),
        ('長崎ヴェルカ', 'アルバルク'), ('長崎ヴェルカ', '千葉ジェッツ')]
out = io.open('C:/Users/user/oshinavi/tmp/x1215/ochan/find2.txt', 'w', encoding='utf-8')
for ks in KEYS:
    out.write('##### %s\n' % ' '.join(ks))
    n = 0
    for e in E:
        blob = json.dumps(e, ensure_ascii=False)
        if all(k in blob for k in ks):
            n += 1
            if n > 6:
                continue
            out.write('== id %s %s｜%s｜%s｜%s\n' % (e['id'], (e.get('name') or '')[:60], (e.get('artist') or '')[:40], (e.get('venue') or '')[:40], e.get('date')))
            for t in e.get('tickets') or []:
                out.write('   - %s｜%s→%s｜%s\n' % (t.get('type'), t.get('startDate'), t.get('date'), (t.get('url') or '')[:100]))
    out.write('  （%d枚）\n' % n)
out.close()
print('ok')
