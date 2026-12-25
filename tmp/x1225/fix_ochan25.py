# -*- coding: utf-8 -*-
# おっちゃんの指摘を売り場の実ページ（12/25 13:2x）で確かめて直す
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ochan25'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text); by = {e['id']: e for e in E}
    for t in by[55928]['tickets']:
        for code, hm in (('P021001', '14:30'), ('P021002', '19:00')):
            if t['url'].endswith('P0030014' + code):
                t['type'] = '先着一般発売（東京 R9年 3/25 %s公演）〜3/24 18:00' % hm
    a = by[67930]
    if 67932 in by and 67933 in by:
        a['tickets'] = []
        for i, pref, md in ((67930, '岐阜', '3/19'), (67932, '愛知', '3/21'), (67933, '大阪', '3/22')):
            a['tickets'].append({'type': '●予約（%s R9年 %s公演）〜3/19 17:00' % (pref, md), 'date': '2027-03-19', 'startDate': '2026-12-24', 'url': by[i]['links']['tiget']})
        a['artist'] = '上野耕路／イントナルモーリ(上野耕路+城戸美有紀)／Tanta Waka(若林尚)／かかし(杉林恭雄/Qujila／河合愼五／小川喬史／海老原颯)／西村哲也with鶴来正基'
        a.update({'date': '2027-03-22', 'dateLabel': '2027年3月19日(金)〜2027年3月22日(月) 岐阜・愛知・大阪', 'venue': '全国ツアー（CAFE&BAR aLFFo／ブラジルコーヒー／雲州堂）', 'prefecture': '岐阜・愛知・大阪', 'verifiedAt': '2026-12-25'})
        E = [e for e in E if e['id'] not in (67932, 67933)]
    s, b, _ = C.locate(text)
    text = text[:s] + C.dump(E, comp, '\r\n') + text[b:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py', '--ids', '55928,67930'], [sys.executable, 'tmp/heal_head_compare_1805.py']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print(c[1], 'rc', r.returncode, (r.stdout + r.stderr).strip()[-900:])
io.open('tmp/x1225/msg_ochan.txt', 'w', encoding='utf-8').write('12/25 昼（commit だけ・昼の push に乗せる）：おっちゃんの指摘を売り場で確かめて直した＝55928 立川晴の輔 品川の2枠に開演 14:30／19:00・上野耕路の世界 3会場（67930・67932・67933）をツアー1枚に、締切を TIGET の表示どおり 3/19 17:00 に・AI一覧で当日の締切の時刻を過ぎた枠を出さない（build_ai_page の closed_already）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n')
