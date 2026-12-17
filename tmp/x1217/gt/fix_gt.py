# -*- coding: utf-8 -*-
# 12/17 昼：今日発売の番人に出た6枠＝係がぴあの生の文字で読んだら全部「予定枚数終了」（締切の欄なし）→ 売り切れの印・飛び先を受付のページに（鍵の中）→ 番人 → commit
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
U = {
    (51549, '4/8公演）12/17'): 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2637451&rlsCd=001',
    (61872, '4/8公演）12/17'): 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2637451&rlsCd=001',
    (57209, '12/27公演）12/17'): 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2645363&rlsCd=001',
    (64183, 'MOVIX八尾'): 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2690221&rlsCd=001',
    (64183, 'TOHOシネマズ梅田'): 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2690574&rlsCd=001',
    (64204, '12/17 10:00発売'): 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2691008&rlsCd=001',
}
out = io.open('tmp/x1217/gt/fix_gt.txt', 'w', encoding='utf-8')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_gt'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
n = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    for e in E:
        for t in e.get('tickets', []):
            for (i, k), u in U.items():
                if e['id'] == i and k in t.get('type', '') and t.get('startDate') == '2026-12-17' and '一般発売' in t.get('type', ''):
                    t['soldout'] = True
                    if not t.get('url'):
                        t['url'] = u
                    n += 1
                    out.write('%d %s → 売り切れ %s\n' % (i, t['type'], t['url']))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r1 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = n == 6 and r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
out.write('直した %d 番人 %s\n' % (n, ok))
if ok:
    io.open('tmp/x1217/gt/msg.txt', 'w', encoding='utf-8').write(
        '12/17 昼（push の前）：今日 10:00 発売で締切の無かったぴあの6枠＝ぴあの受付のページの生の文字で全部「予定枚数終了」（締切の欄なし）→ 売り切れの印と受付のページの飛び先（51549・61872 みなとみらいアフタヌーン 4/8・57209 結界師の一輪華・64183 人生を変えたコント 大阪2館・64204 受難節コンサート）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CZkkEtgxyNX1PUCG3\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1217/gt/msg.txt', 'index.html', 'tmp/x1217/gt/fix_gt.py', 'tmp/x1217/gt/fix_gt.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('commit rc %d\n' % c.returncode)
out.close()
print('ok', n, ok)
