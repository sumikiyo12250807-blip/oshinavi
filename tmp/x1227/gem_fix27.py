# -*- coding: utf-8 -*-
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'gem_fix27'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text)
    e = [x for x in E if x['id'] == 29446][0]
    e['dateLabel'] = '2026年12月28日(月)〜2027年1月27日(水) 東京 TACHIKAWA STAGE GARDEN（12月28日(月)） ／ 動画配信 〜2027年1月27日(水)'
    s, t, _ = C.locate(text)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, comp, '\r\n') + text[t:])
finally:
    os.remove(LK)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py', '--ids', '29446']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print('##', c[1], 'rc', r.returncode, (r.stdout + r.stderr).strip()[-700:])
p = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in p else '\n'
key = '  - 09:13 Gemini の日替わり＝公式で確かめて載せる・翌日の分を入れ直す'
assert p.count(key) == 1
new = ('  - ✅ 済み 12/27 09:13 Gemini の日替わり（VTuber）＝ネオゼロキ Duel の2枚を1枚に（29446・一般発売 〜12/28 17:30・配信 〜1/27 22:00 を足した）／ほか＝vα-liv は載っている・ZAIKO だけの3つ（Re:AcT・クインテ・ぶいかふぇは売り場のページが見つからず）は載せない'
       ' ▶ 夜に聞く：雪花ラミィ 1st LIVE（2/26 東京ガーデンシアター・2次先行 〜1/4 23:59・一般 1/24 12:00・公式 https://hololive.hololivepro.com/events/promesse-de-neige/ ）＝売り場はローチケ・SPWN・ZAIKO だけ＝hololive 会場券と同じ質問（公式ページへの案内なら載せてよいか）'
       ' ▶ 🚨 ZAIKO はブラウザでも開かない（12/27 に5ページ開いてしまった・集めた分は使っていない）')
p = p.replace(key, new)
io.open('plan.md', 'w', encoding='utf-8', newline='').write(p)
