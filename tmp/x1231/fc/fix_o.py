# おっちゃんの6枚（74518〜74523）の札：ファンミ2枚＝ほかのファンミと同じ fanevent・FEST VAINQUEUR＝同じ組のほかのカードと同じ rock・Hi-Fi Un!corn＝同じ組のほかのカードと同じ札／FNC オフィシャル先行の枠を足す
import io, os, re, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, _ = C.locate(s); E = C.load(s); M = {e['id']: e for e in E}
    hf = [e for e in E if re.search(r'un!?i?corn', re.sub(r'\s', '', (e['artist'] or '') + (e['name'] or '')), re.I) and re.search(r'hi.?fi', (e['artist'] or '') + (e['name'] or ''), re.I) and e['id'] != 74523]
    for e in hf: print(e['id'], e['genre'], e['artist'], e['name'], e['date'], [t['type'][:70] for t in e['tickets']])
    hg = next((e['genre'] for e in hf if e['genre'] not in ('new', 'other')), 'kpop')
    for i, g, w in ((74518, 'fanevent', 'ほかのファンミーティングのカードと同じ'), (74521, 'fanevent', 'ほかのファンミーティングのカードと同じ'), (74519, 'rock', '同じ組のカード 37693・73148 と同じ'), (74523, hg, '同じ組のほかのカードと同じ（なければ K-POP）')):
        M[i]['genre'] = g; M[i]['_genreBy'] = w
    t = M[74521]['tickets'][0]; t['type'] = t['type'].strip(); assert t['type'].endswith('1/15')
    k = M[74523]; assert len(k['tickets']) == 1 and k['artist'] == 'Hi-Fi Un!corn'
    k['tickets'].append({'type': 'FNCオフィシャル先行（会員でなくても申し込める・抽選）（大阪・愛知・東京 R9年 3/24〜3/27公演）R9年 1/18 18:00発売 〜R9年 2/7 23:59', 'date': '2027-02-07', 'startDate': '2027-01-18', 'url': k['tickets'][0]['url']})
    n = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(n) == E; C.check(s, n, E)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(n)
finally: os.remove(LK)
p = 'logs/assigned_2026-12-31.md'; L = io.open(p, encoding='utf-8').read().split('\n')
for x, l in enumerate(L):
    for i in (74518, 74519, 74521, 74523):
        if l.startswith('- id=%d ' % i): L[x] = l.replace(' → jpop ', ' → %s ' % M[i]['genre'])
io.open(p, 'w', encoding='utf-8').write('\n'.join(L)); print('ok', hg)
q = 'plan.md'; t = io.open(q, encoding='utf-8', newline='').read(); a = '・公式の読み直しの係が動作中（verify_O_raw.json）→ 合った分だけ inject → 昼の push で公開'; assert a in t
t = t.replace(a, '・✅ 公式の読み直しと合った6件を足した（74518〜74523・Hi-Fi Un!corn は会員でなくても申し込める FNC 先行 1/18〜2/7 も）＝昼の push で公開・NICOLE は電子チケットがローチケ＝hold_nicole.json に外した', 1)
a = '❓夜に聞くリストに足す ⑩ 中森明菜のファンクラブ先行（'; assert a in t; t = t.replace(a, '❓夜に聞くリストに足す ⑩ 中森明菜と NICOLE のファンクラブ先行（どちらも', 1)
io.open(q, 'w', encoding='utf-8', newline='').write(t)
