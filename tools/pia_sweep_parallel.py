# -*- coding: utf-8 -*-
"""ぴあの見直し（pia_soldout_sweep）を、昼の push のあと e+ の照合と並べて回す（2026-12-27 新設）。

  python -X utf8 tools/pia_sweep_parallel.py [--watch <昼の便の記録 noonNN.txt>]

Why：昼の便の鎖は e+ の照合 → e+ の公演の抜け → ぴあの見直し の順で、カードが2万枚に増えて e+ だけで何時間もかかり、
  ぴあの番が来る前に 17:00 の締めで終わっていた（12/20・12/22〜12/26 の6日分が抜けた）。売り場が違うので並べてよい。
やること：①鍵を持たずに下見（途中経過は tmp/pia_sweep_state_<日>.json）→ ②最後まで照合できたら鍵を取って --apply --resume（印を付けるだけ）
止まる時：16:50 を過ぎた／--watch の記録に「ぴあの見直し 組」が出た（昼の便が自分で始めた＝ぴあを2本同時に読まない）
  → 自分が起こした子だけを止める。続きは state から --resume で回せる。
終わりの印：tmp/pia_sweep_parallel_<日>.txt の最後の行。取りこぼしの id は tmp/pia_sweep_missing_ids.txt（heal は人か昼の便の鎖が回す）
"""
import datetime, io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
T = datetime.date.today().isoformat()
LK = 'tmp/x1112/index.lock'
ENV = dict(os.environ, PYTHONIOENCODING='utf-8')
WATCH = sys.argv[sys.argv.index('--watch') + 1] if '--watch' in sys.argv else None
log = io.open('tmp/pia_sweep_parallel_%s.txt' % T, 'a', encoding='utf-8')
def W(m): log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def why_stop():
    n = datetime.datetime.now()
    if (n.hour, n.minute) >= (16, 50): return '16:50 を過ぎた'
    if WATCH and os.path.exists(WATCH) and 'ぴあの見直し 組' in io.open(WATCH, encoding='utf-8').read(): return '昼の便がぴあの見直しを始めた'
    return ''
def sweep(extra):
    out = io.open('tmp/pia_sweep_parallel_out.txt', 'a', encoding='utf-8')
    p = subprocess.Popen([sys.executable, 'tools/pia_soldout_sweep.py', '--resume'] + extra, stdout=out, stderr=out, env=ENV)
    while p.poll() is None:
        w = why_stop()
        if w:
            subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)   # 自分が起こした子とその子だけ
            W('止めた＝' + w); return None
        time.sleep(5)
    return p.returncode
if why_stop():
    W('始めない＝' + why_stop()); sys.exit(3)
W('下見 始め')
rc = sweep([])
W('下見 rc %s' % rc)
if rc != 0: sys.exit(3)
while True:
    if why_stop(): W('印は付けていない＝' + why_stop()); sys.exit(3)
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pia_sweep_parallel'); os.close(fd); break
    except FileExistsError: time.sleep(10)
try:
    rc = sweep(['--apply'])
finally:
    os.remove(LK)
W('印を付けた rc %s' % rc)
W('おわり' if rc == 0 else '🚨 途中で止まった')
