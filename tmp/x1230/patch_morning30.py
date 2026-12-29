# -*- coding: utf-8 -*-
# 朝の便の道具の手直し（1か所ずつ・ちょうど1回見つからなければ止める）
import ast, io, os
os.chdir('C:/Users/user/oshinavi')
P = {
 'tmp/x1230/morning_go30.py': [
  # 鎖29の記録は空白1つ＝もとの探し方（空白2つ）だと、動いている吉本をもう1本起こしてしまう
  ("'night_fany29.py  開始' not in", "'night_fany29.py 開始' not in"),
  # 夜に入れなかった「ぴあ全体の締切」を、朝の便のあとに1本だけ
  ("go(D + 'am_seq30.py')\n", "go(D + 'am_seq30.py')\nif not os.path.exists(N + 'rest29_all.cdone'):\n    W('rest29 all 開始')\n    r = subprocess.run([sys.executable, N + 'rest29.py', 'all'], env=env)\n    W('rest29 all rc=%d' % r.returncode)\n    io.open(N + 'rest29_all.cdone', 'w').write(str(r.returncode))\n"),
 ],
 'tmp/x1229/rest29.py': [
  ("n.replace(hour=6, minute=10)", "(n.replace(hour=6, minute=10) if n.hour < 6 else n.replace(hour=12, minute=0))"),
  ("'12/30 夜中（commit だけ）：ぴあ全体の締切", "'12/30（commit だけ）：ぴあ全体の締切"),
 ],
 'tmp/x1229/overnight_1229.py': [
  # 朝の便（e+ の締切・振り分けの照合）と同時に e+ を叩かない＝朝の便が終わるまで待つ（10:00 で待つのをやめる）
  ("_n = datetime.datetime.now()\nSTOP", "while datetime.datetime.now().hour in (6, 7, 8, 9) and not os.path.exists('tmp/x1230/am_seq30.done'):\n    time.sleep(20)\n_n = datetime.datetime.now()\nSTOP"),
 ],
 'tmp/x1230/assign30.py': [("（夜通しの ぴあ発売前 101・ぴあ発売中 ほか）", "（夜通しで集めた分 ほか）")],
 'tmp/x1230/pool_fix30.py': [("（昨夜 04:0x〜05:1x の一覧で", "（今朝 6:48〜 に引いた一覧で")],
}
out = {}
for f, L in P.items():
    s = io.open(f, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    for a, b in L:
        a, b = a.replace('\n', nl), b.replace('\n', nl)
        assert s.count(a) == 1, (f, a[:40], s.count(a))
        s = s.replace(a, b)
    ast.parse(s)
    out[f] = s
for f, s in out.items():
    io.open(f, 'w', encoding='utf-8', newline='').write(s)
    print('直した', f)
print(io.open('tmp/x1229/night_chain29.txt', encoding='utf-8').read().splitlines()[-1])
