# -*- coding: utf-8 -*-
# 12/28 1:07 おっちゃんの抜き打ち（report_1227.md）の売り場ページを保存し、本文の要る所だけ書き出す（読むだけ）
import html, io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x1228/pages/'; os.makedirs(D, exist_ok=True)
P = 'https://t.pia.jp/pia/event/event.do?'
E = 'https://eplus.jp/sf/detail/'
T = 'https://ticketdive.com/event/'
L = [('p_aguri1', P + 'eventCd=2645601'), ('p_aguri2', P + 'eventBundleCd=b2672960'),
     ('p_tag1', P + 'eventBundleCd=b2670377'), ('p_tag2', P + 'eventCd=2630899'),
     ('p_shidara', P + 'eventCd=2620844'), ('p_fushi', P + 'eventCd=2641325'), ('p_bara', P + 'eventCd=2548150'),
     ('p_rabbit', P + 'eventCd=2639584'), ('p_tjpw', P + 'eventCd=2693223'), ('p_mori', P + 'eventCd=2643405'),
     ('e_misui20', E + '4324220001-P0030021P021001'), ('e_misui13', E + '4324220001-P0030013P021001'), ('e_misui24', E + '4324220001-P0030024P021001'),
     ('e_aguri', E + '3545230001-P0030014P021001'), ('e_nakibou', E + '4626290001-P0030001P021001'),
     ('t_musen', T + 'FNoh5xBbWXf98NGg8zZT'), ('t_toa', T + 'toa-0320'), ('t_miraizu', T + 'B34nqTAOGSJeI0Wpj03M'), ('t_osufes', T + 'osufes_3man_0227'),
     ('o_aguri', 'https://ody-inc.com/release/oonishiaguri_270130.html'), ('o_aguri2', 'https://aguri-onishi.com/contents/1135860'),
     ('o_shidara', 'https://shidara.co.jp/news/3278/'), ('o_bara', 'https://cms.nntt.jac.go.jp/opera/derrosenkavalier/'),
     ('o_rabbit', 'https://www.nagai-bunka.jp/event/34286/'), ('o_mori', 'https://columbia.jp/morisakiwin/live.html'),
     ('c_ukine', 'https://stage.corich.jp/stage/523508'), ('c_donju', 'https://stage.corich.jp/stage/528128')]
for n, u in L:
    f = D + n + '.html'
    if not os.path.exists(f) or os.path.getsize(f) < 1000:
        r = subprocess.run(['curl', '-sL', '-m', '40', '-A', 'Mozilla/5.0', '-w', '%{http_code}', '-o', f, u], capture_output=True, text=True)
        print(n, r.stdout, os.path.getsize(f) if os.path.exists(f) else 0, flush=True)
        time.sleep(4)
    h = io.open(f, encoding='utf-8', errors='replace').read()
    t = re.sub(r'(?s)<(script|style|noscript)[^>]*>.*?</\1>', ' ', h)
    t = re.sub(r'[ \t　]+', ' ', html.unescape(re.sub(r'<[^>]+>', '\n', t)))
    t = '\n'.join(x.strip() for x in t.splitlines() if x.strip())
    io.open(D + n + '.txt', 'w', encoding='utf-8').write(u + '\n' + t)
