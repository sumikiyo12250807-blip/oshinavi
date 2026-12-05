# -*- coding: utf-8 -*-
# mk_hawaii.py の写し：姐さんは画面の上（足もと 1920 の 680＝1280 の 453）に立つので、水平線と砂浜を上へ
#  水平線 600→250・砂浜 1000→420（足もとが砂浜に乗る）・ヤシと太陽も同じだけ上へ → hawaii2.mp4
import io, subprocess, sys
D = 'C:/Users/user/oshinavi/tmp/video/matome1209p/'
s = io.open(D + 'mk_hawaii.py', encoding='utf-8').read()
rep = [("HOR = 600 ", "HOR = 250 "), ("SAND = 1000 ", "SAND = 420 "),
       ("(-70, 330)", "(-70, -20)"), ("(W - 290, 300)", "(W - 290, -50)"),
       ("((70, 1250, 34, 0), (665, 1100, 28, 2))", "((70, 1240, 34, 0), (660, 1180, 28, 2))"),
       ("im = Image.new('RGBA', (360, 900), (0, 0, 0, 0))\n    d = ImageDraw.Draw(im)",
        "im = Image.new('RGBA', (360, 1400), (0, 0, 0, 0))\n    d = ImageDraw.Draw(im)\n    d.line([(60, 890), (60, 1400)], fill=(70, 40, 60, 255), width=26)"),
       ("D + 'hawaii.mp4'", "D + 'hawaii2.mp4'"), ("'hawaii_f%03d.png'", "'hawaii2_f%03d.png'"),
       ("((150, 170, 1.0), (560, 280, 0.8))", "((150, 80, 0.8), (560, 150, 0.6))"),
       ("((90, 1180, 1.0), (640, 1215, 0.8))", "((110, 1120, 1.0), (600, 1060, 0.8))")]
for a, b in rep:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
io.open(D + 'mk_hawaii2_run.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, D + 'mk_hawaii2_run.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-200:], r.stderr[-800:])
