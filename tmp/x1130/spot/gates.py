# -*- coding: utf-8 -*-
# 11/30 抜き打ちの直しのあと：画面の番人・gate_fields・CRCRLF → 通ったら commit
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1130/spot/'
log = io.open(D + 'gates.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:100], r.returncode, r.stdout.strip()[-2500:], r.stderr.strip()[-600:])); log.flush()
    return r
r = run(['node', 'tools/gate_badge_render.js'])
g = run([sys.executable, 'tools/gate_fields.py'])
h = io.open('index.html', encoding='utf-8', newline='').read()
log.write('CRCRLF %d\n' % h.count('\r\r\n'))
if r.returncode == 0 and h.count('\r\r\n') == 0:
    io.open(D + 'msg_spot.txt', 'w', encoding='utf-8').write(
        '11/30 昼の抜き打ち30件（commit だけ・夜の push で公開）：🔴0・🟠4＋お昼の宿題1\n'
        '- 2168 This is LAST：ぴあ抽選先行（福岡）が 12:00 に始まった＝「〜12/23 23:59」に／受付中なのに無かった先行3つ（東京 プレイガイド先行一次 〜12/13・愛知 プレリザーブ 〜12/14・北海道 プレリザーブ 〜12/9）を足した\n'
        '- 22812 ルミネ 平日16時の部ほか FANY 159件：FANY が後から足した出演者を書いた（増えた時だけ）＝新しい道具 tools/fany_artist_grow.py（一覧 JSON だけ読む）を毎朝の振り分け前の直しに入れた／heal_fany.artist_grow がくり返しの名前を1回に\n'
        '- 26894 尾崎亜美：ぴあの［共演］小原礼・是永巧一／55409 濱田芳通&アントネッロ：e+ の出演4人\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_spot.txt', 'index.html', 'tools/fany_artist_grow.py', 'tools/heal_fany.py',
         'tmp/x1130/pool_fix30.py', D + 'sample.py', D + 'brief.md', D + 'result_1.md', D + 'result_2.md', D + 'fix_spot.py', D + 'gates.py'])
else:
    log.write('🚨 番人で止めた＝commit しない\n')
log.close()
