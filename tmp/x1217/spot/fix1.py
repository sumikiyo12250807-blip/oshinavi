# -*- coding: utf-8 -*-
# 12/17 抜き打ち組1の 🔴1・🟠3 を売り場どおりに直す（鍵の中）→ 画面の番人・HEAD比べ → commit
#  66304 濱書房（TIGET 545781）＝濱サポ優先予約は受付終了＝枠を外す／一般予約の締切 1/19 → 1/18 17:59
#  2079 読響マチネー（ぴあ b2666540）＝出演者に指揮・独奏の7人／終わった 10月公演の枠2本を外す
#  64866 私の娘はピンサロ嬢-白-（CoRich 529846）・64754 あいまいな空間（CoRich 522254）＝出演者が団体名だけ→売り場の出演の人を足す
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
out = io.open('tmp/x1217/spot/fix1.txt', 'w', encoding='utf-8')
ADD = {
    2079: ['セバスティアン・ヴァイグレ', '原田慶太楼', 'アニヤ・ビールマイアー', 'ジャン＝ギアン・ケラス', 'ケイト・リウ', '三浦文彰', '鈴木康浩'],
    64866: ['椎名朱音', '青木ラブ', '重道吉樹', '渡辺可奈子', '小倉聖矢', 'つつじあゆこ', '伊藤瑛佑'],
    64754: ['齋藤明里', '草場愛', '村田充', '白濱孝次', '佐藤菜奈子', '武藤志織', '市瀬瑠夏', '実由', '夜凪つむぎ', '柏木佑介'],
}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fix1'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    for e in E:
        if e['id'] in ADD:
            a = e.get('artist') or ''
            e['artist'] = '／'.join([a] + [x for x in ADD[e['id']] if x not in a])
            out.write('%d 出演者 %s\n' % (e['id'], e['artist']))
        if e['id'] == 2079:
            n0 = len(e['tickets'])
            e['tickets'] = [t for t in e['tickets'] if not (t.get('date') or '9').startswith('2026-10')]
            out.write('2079 枠 %d → %d\n' % (n0, len(e['tickets'])))
        if e['id'] == 66304:
            n0 = len(e['tickets'])
            e['tickets'] = [t for t in e['tickets'] if '濱サポ優先予約' not in (t.get('type') or '')]
            for t in e['tickets']:
                if '一般予約' in t.get('type', '') and t.get('date') == '2027-01-19':
                    t['date'] = '2027-01-18'
                    t['type'] = t['type'].replace('発売〜1/19', '発売〜1/18 17:59')
            out.write('66304 枠 %d → %d %s\n' % (n0, len(e['tickets']), [t['type'] for t in e['tickets']]))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r1 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
out.write('番人 %s %s\n' % (ok, r1.stdout.strip()[-200:]))
if ok:
    io.open('tmp/x1217/spot/msg_fix1.txt', 'w', encoding='utf-8').write(
        '12/17 抜き打ち（commit だけ）：組1の 🔴1🟠3 を売り場どおりに＝66304 濱書房の終わった「濱サポ優先予約」を外し一般予約の締切を 1/18 17:59・2079 読響マチネーの指揮と独奏の7人を足し終わった10月公演の枠2本を外す・64866／64754（CoRich）の出演者を団体名だけから出演の人へ\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CZkkEtgxyNX1PUCG3\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1217/spot/msg_fix1.txt', 'index.html', 'tmp/x1217/spot/result_1.md', 'tmp/x1217/spot/fix1.py', 'tmp/x1217/spot/fix1.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('commit rc %d\n' % c.returncode)
out.close()
print('ok')
