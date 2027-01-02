# 夜通し用：「公演名＝名前」だけの371組（525枚）を売り場の出演者の欄と照らし合わせる（ぴあを使うので 0:30 より後・ほかのぴあの道具と同時に回さない）
# 直しは refetch_artist が index.html の鍵を自分で取って書く（この道具を鍵の中で回さない）。終わったら compact → 画面の番人 → commit
import io, os, subprocess, sys
from datetime import datetime
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
h = datetime.now()
if not (0 <= h.hour < 7) or (h.hour == 0 and h.minute < 30): sys.exit('0:30〜7:00 の間だけ回す')
ids = io.open('tmp/x0102/cast_ids.txt', encoding='utf-8').read().strip()
with io.open('tmp/x0102/cast_night.txt', 'w', encoding='utf-8') as f:
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/refetch_artist.py', '--ids', ids, '--apply', '--lock', 'tmp/x1112/index.lock'], stdout=f, stderr=subprocess.STDOUT)
print('exit', r.returncode, io.open('tmp/x0102/cast_night.txt', encoding='utf-8').read().strip().splitlines()[-1])
