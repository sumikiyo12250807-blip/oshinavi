# TicketDive：同名というだけで外していた別の日の公演を入れる（--same-name-ok）。入場券でない販売・出す側・推し活でない集まりは外す
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8'); LK = 'tmp/x1112/index.lock'; log = io.open('tmp/x1231/td_same.txt', 'w', encoding='utf-8')
def W(m): log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush(); print(m[-1500:])
NG = r'サンタコスプレチェキ|【出場者】|キックオフパーティー|足ぷろチケット|反射の統合ワーク|稲門会|生誕パック|応援プロジェクト'
J = json.load(io.open('tmp/x1115/ticketdive/built.json', encoding='utf-8')); a = J['entries']
out = [b for b in a if re.search(NG, b['name'])]; J['entries'] = [b for b in a if b not in out]
W('外す %d：%s' % (len(out), [b['name'][:30] for b in out])); U = [b['links']['ticketdive'] for b in out]
json.dump(J, io.open('tmp/x1231/td_same_built.json', 'w', encoding='utf-8'), ensure_ascii=False)
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    b0 = {e['id'] for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
    r = subprocess.run([sys.executable, 'tools/inject_ticketdive.py', 'tmp/x1231/td_same_built.json', '--same-name-ok', '--apply', '--report', 'tmp/x1231/td_same_report.txt', '--buttons', 'tmp/x1231/td_same_buttons.json'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('inject rc %d %s %s' % (r.returncode, r.stdout[-300:], r.stderr[-600:])); assert r.returncode == 0
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, _ = C.locate(s); E = C.load(s)
    drop = [e for e in E if e['id'] >= 74524 and (e.get('links') or {}).get('ticketdive') in U]
    for e in drop: W('さっき入れた分から外す id%d %s' % (e['id'], e['name']))
    d = {e['id'] for e in drop}; E = [e for e in E if e['id'] not in d]; new = [e['id'] for e in E if e['id'] >= 74524 and e['genre'] == 'new']
    n = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', n)
    cur = [int(x) for x in re.findall(r'\d+', mo.group(1))]; od = new + [x for x in cur if x not in set(new) | d]
    n = n[:mo.start(1)] + ', '.join(map(str, od)) + n[mo.end(1):]
    assert C.load(n) == E and set(od) == {e['id'] for e in E if e['genre'] == 'new'} and '\r\r\n' not in n
    io.open('index.html', 'w', encoding='utf-8', newline='').write(n); json.dump(new, io.open('tmp/x1231/td_new_ids.json', 'w'))
    W('ok 新しく入れた %d・今日の TicketDive 計 %d・カード %d・新着 %d' % (len({e['id'] for e in E} - b0), len(new), len(E), len(od)))
finally: os.remove(LK)
# 今晩からの道具（写し元 td_1115.py）：同名でも別の日は入れる／食い違いの分だけ外して番人をもう一度
p = 'tmp/x1115/td_1115.py'; t = io.open(p, encoding='utf-8', newline='').read()
o = "run(['tools/inject_ticketdive.py', D + 'built.json', '--apply'])"; assert t.count(o) == 1
t = t.replace(o, "run(['tools/inject_ticketdive.py', D + 'built.json', '--apply', '--same-name-ok'])   # 12/31 同名だけで別の日の公演を外していた（1晩で166件）")
o = "if g.returncode != 0 and re.search(r'ng=0 ', g.stdout):"; assert t.count(o) == 1; nl = '\r\n' if '\r\n' in t else '\n'
add = ["# 12/31：公演名が1件変わっただけで 247件が止まった → 食い違いのカードだけ外し（全体の1割まで）、番人をもう一度", "if g.returncode != 0 and not re.search(r'ng=0 ', g.stdout):",
 "    _rep = io.open('tmp/gate_ticketdive_report.txt', encoding='utf-8').read()", "    _u = re.findall(r'🚨 id=\\d+ [^\\n]*\\n\\s+(https://ticketdive\\.com/event/\\S+)', _rep)",
 "    _J = json.load(io.open(D + 'built.json', encoding='utf-8')); _n = len(_J['entries'])", "    if _u and len(_u) <= max(3, _n // 10):",
 "        _J['entries'] = [b for b in _J['entries'] if (b.get('links') or {}).get('ticketdive') not in _u]", "        json.dump(_J, io.open(D + 'built.json', 'w', encoding='utf-8'), ensure_ascii=False)",
 "        W('食い違いの %d件を外して番人をもう一度 %s' % (len(_u), _u))", "        g = run(['tools/gate_ticketdive_slots.py', '--built', D + 'built.json'])", o]
io.open(p, 'w', encoding='utf-8', newline='').write(t.replace(o, nl.join(add)))
compile(io.open(p, encoding='utf-8').read(), p, 'exec')
rep = io.open('tmp/gate_ticketdive_report.txt', encoding='utf-8').read(); W('試し %s' % re.findall(r'🚨 id=\d+ [^\n]*\n\s+(https://ticketdive\.com/event/\S+)', rep))
