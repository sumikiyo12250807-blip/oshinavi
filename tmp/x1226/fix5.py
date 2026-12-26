# -*- coding: utf-8 -*-
# 会期が枠の公演日より前で切れていた5枚（イープラスの公演日・会場を読んで直す／蓮ノ空・BE:FIRST は枠の公演日と登録の会場から）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
F = {
    33573: dict(date='2027-01-24', dateLabel='2026年11月28日(土)〜2027年1月24日(日) 全国ツアー'),
    45836: dict(dateLabel='2027年1月30日(土)〜2027年2月7日(日) 愛知・福岡', venue='Aichi Sky Expo ホールA／マリンメッセ福岡B館', prefecture='愛知・福岡'),
    49920: dict(dateLabel='2027年3月27日(土)〜2027年3月28日(日) 京都・愛知', venue='京都磔磔／名古屋TOKUZO', prefecture='京都・愛知'),
    54258: dict(date='2027-02-28', dateLabel='2026年11月1日(日)〜2027年2月28日(日) 東京 東急歌舞伎町タワー 4F'),
    59237: dict(dateLabel='2027年1月11日(月)〜2027年4月4日(日) 全国ツアー'),
}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix5'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); by = {e['id']: e for e in E}
    for i, d in F.items():
        by[i].update(d)
    for a, b in (('R9年 1/1公演', 'R9年 1/1〜2/28公演'), ('R9年 1/4公演', 'R9年 1/4〜2/26公演')):
        t = [t for t in by[54258]['tickets'] if a in t['type']]; assert len(t) == 1
        t[0]['type'] = t[0]['type'].replace(a, b)
    p, end, _ = C.locate(h); x = h[:p] + C.dump(E, True, '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
finally:
    os.remove(LK)
for a in ([sys.executable, '-X', 'utf8', 'tools/fill_span_from_slots.py'], ['node', 'tools/gate_badge_render.js']):
    r = subprocess.run(a, capture_output=True); print(r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace'))
r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/gate_fields.py', '--ids', ','.join(map(str, F))], capture_output=True); print(r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')[-1500:])
