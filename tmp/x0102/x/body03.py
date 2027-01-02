# 読んだ売り場のページから中身だけ（読むだけ）。FANY と CoRich の足りない所は読み足す
import html, io, os, re, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
D = 'C:/Users/user/AppData/Local/Temp/claude/s/325036376371/scratchpad/x0103src/'
M = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]+')
for k, u in (('fany69358', 'https://ticket.fany.lol/event/detail/24591'), ('corich68431', 'https://stage.corich.jp/stage/532818'), ('corich71898', 'https://stage.corich.jp/stage/531593')):
    if os.path.exists(D + k + '.txt'): continue
    try:
        s = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read().decode('utf-8', 'replace')
        t = html.unescape(re.sub(r'<[^>]+>', '\n', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S)))
        io.open(D + k + '.txt', 'w', encoding='utf-8').write(M.sub('（メール）', re.sub(r'\s*\n\s*', '\n', re.sub(r'[ \t　]+', ' ', t)).strip()))
    except Exception as x: print(k, x)
    time.sleep(2)
KEY = {'fany69358': ('お珠', 900), 'corich68431': ('最終審査', 1600), 'corich71898': ('ビッグバン', 1500), '70935': ('一輪の花', 900), '73425': ('にこっと', 900), '74031': ('投げ銭', 900), '70730': ('コンセプト', 900), '71236': ('Venus', 800), '55530': ('故郷', 600), '63966': ('ULTIMATE', 700), '74807': ("I'M HOME", 600), '63930': ('同窓', 600), '64487': ('もちつき', 900), '72566': ('300本', 700), '73962': ('からくり', 500), '75067': ('終了', 500)}
for k, (w, n) in KEY.items():
    try: t = io.open(D + k + '.txt', encoding='utf-8').read()
    except Exception as x: print('\n##', k, x); continue
    p = [m.start() for m in re.finditer(re.escape(w), t)]; i = p[1] if len(p) > 1 else p[0] if p else 0
    print('\n##', k, len(t), t[i:i + n].replace('\n', ' / '))
