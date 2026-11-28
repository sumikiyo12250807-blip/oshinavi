# -*- coding: utf-8 -*-
# 11/29 朝 TicketDive 94件の直しのあと：
#  ① 番人が「公演名が違う」と出した4件の名前を売り場のページどおりにする（60155 は登録が 11/27・ページは 12/27）
#  ② 作り直しで枠の括弧の県が抜け、カードが2県以上なので fill_slot_pref が入れられなかった枠＝HEAD の同じ公演日の枠の県を戻す
#  鍵の中で書く（commit は鍵の外で別に）
import io, os, re, sys, json, subprocess, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
NAMES = {
    53236: '【ライブ】上野AL-TEMA 12/17 2部 DD SA OG EX FK NS',
    58080: '11/30(月) <無銭>  1部制  革命-DOPENESS-・れべるあっぷ・Dear≠Nova・White Lily・LUCERA',
    58081: '11/30(月) <無銭>  ~ RoseLeum 柳瀬卒業公演・CØDE:LOVER きいち卒業公演 ~ Primera・Miscurrous・RoseLeum・Regulus nova・DIS:ORDER・CØDE:LOVER',
    60155: '2026/12/27(日) FOCUS撮影会',
}
ids = set(json.load(io.open('tmp/x1128/h_ids_0237.json', encoding='utf-8'))['ticketdive.com'])
head = C.load(subprocess.run(['git', 'show', 'HEAD~1:index.html'], capture_output=True).stdout.decode('utf-8'))
H = {e['id']: e for e in head}
out = io.open('tmp/x1128/td_fix_after94.txt', 'w', encoding='utf-8')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_fix_after94'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    src = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(src)
    n_name = n_pref = 0
    for e in E:
        if e['id'] in NAMES:
            out.write('名前 id%d 「%s」→「%s」\n' % (e['id'], e.get('name'), NAMES[e['id']]))
            e['name'] = NAMES[e['id']]; n_name += 1
        if e['id'] not in ids:
            continue
        old = H.get(e['id'])
        if not old:
            continue
        for t in e.get('tickets') or []:
            ty = t.get('type') or ''
            m = re.search(r'（(\d{1,2}/\d{1,2})(?: [\d:]+)?公演）', ty)   # 括弧に県が無い枠
            if not m or 'ticketdive' not in (t.get('url') or ''):
                continue
            md = m.group(1)
            ps = set()
            for ot in old.get('tickets') or []:
                mm = re.search(r'（(\S+?) (?:R\d+年 )?%s(?: [\d:]+)?公演）' % re.escape(md), ot.get('type') or '')
                if mm:
                    ps.add(mm.group(1))
            if len(ps) == 1:
                p = ps.pop()
                t['type'] = ty[:m.start()] + '（%s %s' % (p, ty[m.start() + 1:])
                out.write('県 id%d %s → %s\n' % (e['id'], ty[:60], t['type'][:60])); n_pref += 1
            else:
                out.write('⚠️県が決まらない id%d %s 候補=%s\n' % (e['id'], ty[:60], sorted(ps)))
    a, b, _ = C.locate(src)
    s2 = src[:a] + C.dump(E, C.is_compact(src), '\r\n') + src[b:]
    assert s2.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s2)
    out.write('名前 %d・県 %d\n' % (n_name, n_pref))
finally:
    os.remove(LK)
out.close()
print('ok')
