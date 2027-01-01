# カードのボタンの手直し＋トップに読み込みの1行を足す（1回だけ回す）
import io, os, json
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:50], s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub('js/oshi.js', [
    ('gap:7px;margin:4px 10px 8px}', 'gap:7px;margin:12px 10px 8px}.os-card [hidden]{display:none}'),
    ('      dates(ev).forEach(function (x) {\n', '      b.appendChild(el("p", "note", "発売日や締切があとで変わっても、カレンダーの予定は自動では直りません。"));\n      dates(ev).forEach(function (x) {\n'),
    ('      var on = people(card.dataset.id).some(function (x) { return has(x.n); });\n', '      var ps = people(card.dataset.id), on = ps.some(function (x) { return has(x.n); });\n      b.hidden = !ps.length;   /* 名前のページがない公演には出さない */\n'),
    ('    if (load().length) getMap().then(markAll, function () {});\n', '    var early = function () { getMap().then(markAll, function () {}); };   /* 画面が出たあとで表を読む */\n    if (load().length || document.readyState === "complete") early(); else window.addEventListener("load", function () { setTimeout(early, 1500); });\n'),
])
sub('tmp/x0101/council/test_card.py', [("shut=()=>{const d=Q('dialog');if(d)d.close()}", "shut=()=>D().querySelectorAll('dialog').forEach(d=>d.remove())"),
    ("P('ボタン '+[...cs[0]", "await W(3000);P('推しボタンが隠れたカード '+D().querySelectorAll('.os-card .os-b[hidden]').length+'/24');P('ボタン '+[...cs[0]")])
LK = 'tmp/x1112/index.lock'
fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); T = '<script src="js/oshi.js" defer></script>'
    assert T not in s and s.count('\r\n</body>') == 1
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s.replace('\r\n</body>', '\r\n' + T + '\r\n</body>'))
finally: os.remove(LK)
m = json.load(open('js/ev_artists.json', encoding='utf-8')); print('名前を引けるカード', len(m['e']), '／名前', len(m['n']))
