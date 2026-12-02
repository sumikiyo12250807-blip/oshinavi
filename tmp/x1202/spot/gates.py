# -*- coding: utf-8 -*-
# 12/2 抜き打ちの直しのあと：fill_slot_pref → 画面の番人・gate_fields・HEAD比べ・CRCRLF → 通ったら commit（夜の push で公開）
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1202/spot/'
log = io.open(D + 'gates.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:100], r.returncode, r.stdout.strip()[-2500:], r.stderr.strip()[-600:])); log.flush()
    return r
run([sys.executable, 'tools/fill_slot_pref.py', '--apply'])
r = run(['node', 'tools/gate_badge_render.js'])
g = run([sys.executable, 'tools/gate_fields.py'])
hc = run([sys.executable, 'tmp/heal_head_compare_1805.py'])
h = io.open('index.html', encoding='utf-8', newline='').read()
log.write('CRCRLF %d\n' % h.count('\r\r\n'))
gone = {int(x) for x in re.findall(r'^id(\d+) ', hc.stdout, re.M)}
SEEN = {51991, 27767}   # 作り直しで枠が替わった・販売終了の印（目で見た）
log.write('HEAD比べで出た id %s ／ 見ていない id %s\n' % (sorted(gone), sorted(gone - SEEN)))
ok = '描画失敗0' in (r.stdout + r.stderr) and h.count('\r\r\n') == 0 and not (gone - SEEN)
if ok:
    io.open(D + 'msg_spot.txt', 'w', encoding='utf-8').write(
        '12/2 昼（commit だけ・夜の push で公開）：抜き打ち30件 🔴2・🟠9（tmp/x1202/spot/rootcause.md）\n'
        '- 51991 岡山謎解きフェスティバル（TIGET）：【日曜】入場券を 12/6公演に・会期 12/5〜12/6（12/6 朝に消えるところだった）＝tiget_harvest が帯だけに名前のある券種の日付を捨てていた → 券種の日付の欄を読む\n'
        '- 27767 試作品vol2（TIGET）：主催者が非公開＝販売終了の印＝heal_tiget が 🔒非公開の id にも印を付ける\n'
        '- 舟木一夫：e+ の長野 4/9 を 38925 に／ぴあのカード 52908 和歌山・36207 愛知・55338 浜松に e+ の受付／昼の道具に gate_eplus_tour_shows --third（手順書にあるのに写しに入っていなかった）\n'
        '- 41517 和田唱：e+ の関西 Billboard Live OSAKA 2/28 2回（12/4 12:00 発売）／3699 NOISEMAKER：愛知 RAD HALL 12/12（予定枚数終了）\n'
        '- 出演者：5933 サルゴリラ・17104 佐藤有沙／五島史誉・50095 国吉佑樹ほか3人・23568 新国立劇場バレエ団ほか8人・30604 4団体（伝統にも）\n'
        '- 県：4928 アイスリボン（神奈川を外し埼玉の会場）・53259 夜光性アミューズ（空→これからの8県）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_spot.txt', 'index.html', 'tools/tiget_harvest.py', 'tools/heal_tiget.py',
         'tmp/x1202/noon02.py', 'tmp/x1202/mk_noon02.py', D + 'sample.py', D + 'brief.md', D + 'result_1.md', D + 'result_2.md',
         D + 'rootcause.md', D + 'fix_spot.py', D + 'fix_spot_b.py', D + 'gates.py', D + 'run.py'])
else:
    log.write('🚨 番人か HEAD比べで止めた＝commit しない\n')
log.close()
print('ok' if ok else 'stop')
