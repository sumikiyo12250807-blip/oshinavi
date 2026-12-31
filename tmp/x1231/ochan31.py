# -*- coding: utf-8 -*-
# 12/31 20時台 おっちゃんの抜き打ち30件＝売り場で裏を取った分だけ直す（鍵の中で読み直して書く）
#  ① 64887 劇団口約束＝CoRich の公演名『ケチャップ・オブ・ザ・デッド』・【発売日】2027/01/10（時刻はページに無い＝入れない）
#  ② 65240 SORACAFE 1/1＝「参加チケット」が closed・残り0。残りは差し入れ・応援の券だけ
#  ③ 68467 BODY＝e+ の先着一般発売 〜3/27 18:00（受付中）を足す
#  ④ SEKAIE 3枚＝公演名に「大阪公演／福岡公演／名古屋公演」とある＝県を入れる
import io, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
# --- 道具：入場券が全部売り切れで、残りが差し入れ・応援の券だけなら売り切れ
p = 'tools/build_ticketdive_entries.py'
t = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
if 'def is_extra(' not in t:
    def rep(a, b):
        global t
        a, b = a.replace('\n', nl), b.replace('\n', nl)
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    rep("def build(ev, today, now=None, place_table=False):\n",
        "def is_extra(t):\n"
        "    \"\"\"入場券でない券（差し入れ・投げ銭・応援チケット・記念写真）。12/31 65240 SORACAFE＝入場券は残り0なのに販売中と出ていた。\"\"\"\n"
        "    n = t.get('name') or ''\n"
        "    return bool(re.search(r'差し?入れ|投げ銭|投げチャイ|応援チケット|記念写真|撮影券', n)) and not re.search(r'入場|参加|観覧|前売|当日券|予約', n)\n"
        "\n\n"
        "def build(ev, today, now=None, place_table=False):\n")
    rep("            rates = [t.get('remainingRate') for t in ts]\n",
        "            ts = [t for t in ts if not is_extra(t)] or ts   # 入場券があれば入場券だけで売り切れを決める\n"
        "            rates = [t.get('remainingRate') for t in ts]\n")
    rep("    # 状態が分からない（受付期間の内・残りあり・status closed）＝載せない\n",
        "    # 入場券は 0・残りは差し入れだけ＝売り切れ（入場券に残りがあれば販売中のまま）\n"
        "    b = json.loads(json.dumps(base))\n"
        "    b['infos'][0]['types'] = [{'name': '参加チケット', 'stageIds': ['S1'], 'remainingRate': 0, 'status': 'closed'},\n"
        "                              {'name': '1drink 差し入れ', 'stageIds': ['S1'], 'remainingRate': 1, 'status': 'applied'}]\n"
        "    assert build(b, today, now)[0]['tickets'][0].get('soldout') is True\n"
        "    b['infos'][0]['types'][0].update(remainingRate=1, status='applied')\n"
        "    assert not build(b, today, now)[0]['tickets'][0].get('soldout')\n"
        "    assert not is_extra({'name': '応援チケット（入場券付き）'})\n"
        "    # 状態が分からない（受付期間の内・残りあり・status closed）＝載せない\n")
    with io.open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(t)
    print('道具を直した')
L = 'tmp/x1112/index.lock'
fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan31'); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, E = C.locate(s)
    B = {e['id']: e for e in E}
    e = B[64887]; k = e['tickets'][0]
    assert k['startDate'] == '2026-12-31' and k['type'].endswith('12/31発売〜')
    e['name'] = 'ケチャップ・オブ・ザ・デッド'; k['type'] = k['type'].replace('12/31発売〜', '1/10発売〜'); k['startDate'] = '2027-01-10'
    k = B[65240]['tickets'][0]; assert len(B[65240]['tickets']) == 1
    k['soldout'] = True; k['soldoutSince'] = '2026-12-31'
    e = B[68467]; U = 'https://eplus.jp/sf/detail/4648800001-P0030001P021001'
    assert not e['links'].get('eplus')
    e['links']['eplus'] = U
    e['tickets'].append({'type': '先着一般発売（東京 R9年 3/28公演）〜3/27 18:00', 'date': '2027-03-27', 'startDate': '2026-12-31', 'url': U})
    for i, w, pf in ((71212, '大阪公演', '大阪'), (74720, '福岡公演', '福岡'), (74736, '名古屋公演', '愛知')):
        e = B[i]; assert w in e['name'] and not e['prefecture'], i
        e['prefecture'] = pf; e['dateLabel'] += ' ' + pf
        for k in e['tickets']:
            assert '（R9年' in k['type']; k['type'] = k['type'].replace('（R9年', '（%s R9年' % pf, 1)
        e['_review'] = e['_review'].split(' / 県：')[0]
    out = s[:a] + C.dump(E, True, '\r\n') + s[b:]
    print('check', C.check(s, out, E))
    with io.open('index.html', 'w', encoding='utf-8', newline='') as f:
        f.write(out)
    for i in (64887, 65240, 68467, 71212, 74720, 74736):
        print(i, B[i]['name'][:30], B[i]['prefecture'], [x['type'] + (' 売切' if x.get('soldout') else '') for x in B[i]['tickets']])
finally:
    os.remove(L)
