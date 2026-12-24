# -*- coding: utf-8 -*-
# 12/24 夕：新着に足した 71706・71707 の欄を直す（鍵の中）
#  71706 名前＝ぴあの公演名「まくべつ格別落語まつり 特別興行 第五回『東西落語名人会』」
#  71707 名前＝「浮現祭 EMERGE FEST 2027」・県＝台湾（「全国」は日本の全国ツアーの意味＝嘘になる・feedback_kaigai_is_area）・会期の文・枠の括弧も台湾
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
o = io.open('tmp/x1224/x/fix_miss25.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_miss25'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(s)
    E = C.load(s)
    n = 0
    for e in E:
        if e['id'] == 71706:
            e['name'] = 'まくべつ格別落語まつり 特別興行 第五回『東西落語名人会』'
            n += 1
        if e['id'] == 71707:
            e['name'] = '浮現祭 EMERGE FEST 2027'
            e['prefecture'] = '台湾'
            e['dateLabel'] = '2027年2月20日(土)〜2027年2月21日(日) 台湾 台中・清水 鰲峰山運動公園'
            for t in e['tickets']:
                t['type'] = t['type'].replace('（全国 ', '（台湾 ')
            n += 1
    assert n == 2
    out = C.dump(E, comp, '\r\n')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    o.write('直した %d / CRCRLF %d\n' % (n, out.count('\r\r\n')))
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('画面の番人 %s\n' % ('描画失敗0' if '描画失敗0' in r.stdout else r.stdout[-500:]))
io.open('tmp/x1224/x/msg_fix_miss25.txt', 'w', encoding='utf-8').write(
    '12/24 夕（commit だけ・夜の push で公開）：新着に足した2件の欄＝71706 名前をぴあの公演名（まくべつ格別落語まつり『東西落語名人会』）に／71707 浮現祭 EMERGE FEST 2027 の県を「全国」→「台湾」（海外はエリア）・名前・会期の文・枠の括弧\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BYSMN7nd7NWgPZksK\n')
r2 = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1224/x/msg_fix_miss25.txt', 'index.html', 'tmp/x1224/x/fix_miss25.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('commit %d\n' % r2.returncode)
o.close()
print('ok')
