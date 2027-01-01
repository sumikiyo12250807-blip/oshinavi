# 県が空のカード（TicketDive・TIGET・これからの公演・会場1つ）の売り場のページから住所の県を読む → pref_addr.json（見るだけ）
#  決め方：会場の名前のうしろ250字以内に「都道府県＋市区町村」があり、その県が1つだけのとき。それ以外は「分からない」
import html, io, json, re, sys, time, urllib.request
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read()); T = '2027-01-01'
P = '北海道|青森県|岩手県|宮城県|秋田県|山形県|福島県|茨城県|栃木県|群馬県|埼玉県|千葉県|東京都|神奈川県|新潟県|富山県|石川県|福井県|山梨県|長野県|岐阜県|静岡県|愛知県|三重県|滋賀県|京都府|大阪府|兵庫県|奈良県|和歌山県|鳥取県|島根県|岡山県|広島県|山口県|徳島県|香川県|愛媛県|高知県|福岡県|佐賀県|長崎県|熊本県|大分県|宮崎県|鹿児島県|沖縄県'
ADR = re.compile('(' + P + r')\s*[一-龥ぁ-んァ-ヶー]{1,7}[市区町村郡]')
b = [e for e in E if not e['prefecture'] and e['date'] >= T and not re.search('[／/]|他$|未定|配信|WEB', e['venue'])]
out = []; n = 0
for e in b:
    u = next((t['url'] for t in e['tickets'] if t.get('url') and ('ticketdive.com/event/' in t['url'] or 'tiget.net/events/' in t['url'])), None)
    if not u: continue
    n += 1; time.sleep(1.2)
    try: h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'replace')
    except Exception as x: out.append([e['id'], e['venue'], u, None, '読めない %s' % x]); continue
    x = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', ' ', h, flags=re.S))); x = re.sub(r'\s+', ' ', x)
    v = re.sub(r'\s+', ' ', re.split('[（(]', e['venue'])[0]).strip(); hit = []
    for m in re.finditer(re.escape(v), x, re.I):
        a = ADR.search(x[m.end():m.end() + 250])
        if a: hit.append((a.group(1), x[m.start():m.end() + a.end()][:160]))
    ps = {k for k, _ in hit}
    out.append([e['id'], e['venue'], u, re.sub('[都府県]$', '', ps.pop()) if len(ps) == 1 else None, hit[0][1] if hit else ''])
    json.dump(out, io.open('tmp/x0101/pref_addr.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
ok = [o for o in out if o[3]]
print('県が空（会場1つ）', len(b), '／見たページ', n, '／県が分かった', len(ok), '／読めない', sum('読めない' in o[4] for o in out))
for o in ok: print(o[0], o[1][:24], '→', o[3], '｜', o[4][:110])
