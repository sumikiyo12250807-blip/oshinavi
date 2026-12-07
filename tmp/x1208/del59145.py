# -*- coding: utf-8 -*-
# 12/8 朝 59145 長崎に響く、サクソフォン を外す（ぴあの公演ページ・紹介ページとも取り下げ・ぴあ/e+ 検索 0・係の独立確認も「消すのは誤りではない」）
#  鍵は書く間だけ → 放してから commit.py（commit.py は自分で鍵を取る＝入れ子にしない）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
ID = 59145
out = io.open('tmp/x1208/del59145.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'del59145'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(h)
    n0 = len(E)
    gone = [e for e in E if e['id'] == ID]
    E = [e for e in E if e['id'] != ID]
    s, end, _ = C.locate(h)
    h2 = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    assert len(C.load(h2)) == n0 - len(gone)
    assert h2.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(h2)
    out.write('外した %d 件 %s\n' % (len(gone), [(e['id'], e['name']) for e in gone]))
finally:
    os.remove(LK)
if gone:
    lg = 'logs/removed_2026-12-08.md'
    head = '' if os.path.exists(lg) else '# 2026-12-08 に外したカード\n'
    io.open(lg, 'a', encoding='utf-8').write(head +
        '\n- 59145 長崎に響く、サクソフォン 音楽とともに、ふるさとへ（R9年 3/22 長崎県美術館 ホール・内山裕貴／秋元一夢／方波見一真）＝ぴあの公演ページと紹介ページを取り下げ（「ご指定の公演情報が見つかりませんでした」・紹介ページ 404）・ぴあ/e+ の検索 0・主催の団体サイトにも告知なし・ほかの売り場なし（係の独立確認も同じ）\n'
        '  https://t.pia.jp/pia/event/event.do?eventCd=2645903\n'
        '  https://lp.p.pia.jp/event/classic/516066/index.html\n')
    io.open('tmp/x1208/del59145_msg.txt', 'w', encoding='utf-8').write(
        '12/8 朝（commit だけ・朝の push）：59145 長崎に響く、サクソフォン（R9年 3/22 長崎県美術館）を外した＝ぴあが公演ページ・紹介ページとも取り下げ・ぴあ/e+ 検索 0・主催の団体サイトにも告知なし（係の独立確認も同じ）／logs/removed_2026-12-08.md\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1208/del59145_msg.txt', 'tmp/x1208/del59145.py', 'tmp/x1208/del59145.txt'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('commit rc=%d %s\n' % (c.returncode, c.stderr[-300:]))
out.close()
print('ok')
