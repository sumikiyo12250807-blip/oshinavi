# フラカン 39382（ツアー）・45034（四日市）に足すイープラスの公演の報告を作る（add_eplus_tour_shows が読む形）
import io, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools'); sys.stdout.reconfigure(encoding='utf-8')
import eplus_word_koen as K, compact_events as C, json
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
have = json.dumps([[t.get('url') for t in e['tickets']] for e in E])
R = {39382: [], 45034: []}
for d in sorted((K.simp(r) for r in K.koen_by_word('0000000793')), key=lambda d: d['date']):
    u = d['url'].split('?')[0]
    if u in have or not d['name'].strip().startswith('フラワーカンパニーズ') or d['date'] < '20270101': continue
    R[39382 if '0039320001-' in u else 45034].append((d, u))
o = ''
for i, L in R.items():
    if L: o += '🚨 id=%d フラワーカンパニーズ\n' % i
    for d, u in L:
        x = d['date']; o += '    %s-%s-%s %s %s 予定枚数終了  %s\n' % (x[:4], x[4:6], x[6:], d['pref'], d['venue'].replace(' ', '　'), u)
io.open('C:/Users/user/oshinavi/tmp/x1229/fk_report.txt', 'w', encoding='utf-8').write(o); print(o)
