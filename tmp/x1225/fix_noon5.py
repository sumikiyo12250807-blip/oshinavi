# -*- coding: utf-8 -*-
# 12/25 昼：今日発売の番人に出た5枚（ぴあの実ページ 13:27 で確認）＋抜き打ち 組2 の🟠2枚
import io, os, sys, time, subprocess
from concurrent.futures import ThreadPoolExecutor
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_noon5'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text); by = {e['id']: e for e in E}
    for i in (65958, 68860, 71919):   # 締切つきの枠がもう入っている＝発売前の形の残りを外す
        ts = by[i]['tickets']
        old = [t for t in ts if t['type'].endswith('発売') and t['date'] == '2026-12-25']
        assert len(old) == 1 and len(ts) == 2, i
        by[i]['tickets'] = [t for t in ts if t is not old[0]]
    for i, lab in ((60355, '東京 R9年 1/6公演'), (65427, '愛知 R9年 2/2公演')):   # 予定枚数終了
        t = by[i]['tickets'][-1]
        assert t['date'] == '2026-12-25', i
        t.update({'type': '一般発売（%s）' % lab, 'date': by[i]['date'], 'soldout': True, 'soldoutSince': '2026-12-25'})
    by[60355]['artist'] = '奈緒／坂東龍汰／中島歩／山西竜矢'
    if '沢田研二' not in by[65427]['artist']:
        by[65427]['artist'] = '沢田研二／' + by[65427]['artist']
    e = by[30605]; e['_extraGenres'] = ['hougaku']; e['extraGenres'] = ['hougaku']
    by[68820]['prefecture'] = '東京'
    by[68820]['tickets'][0]['type'] = '●前売りチケット（来場（5名限定））（東京 R9年 2/16公演）〜2/15 23:59'
    s, b, _ = C.locate(text)
    text = text[:s] + C.dump(E, comp, '\r\n') + text[b:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def go(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return '%s rc %d %s' % (c[1], r.returncode, (r.stdout + r.stderr).strip()[-900:])
with ThreadPoolExecutor(3) as ex:
    for x in ex.map(go, (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py', '--ids', '65958,68860,71919,60355,65427,30605,68820'], [sys.executable, 'tools/gate_today_started.py'])):
        print(x)
io.open('tmp/x1225/msg_noon5.txt', 'w', encoding='utf-8').write('12/25 昼（commit だけ・昼の push に乗せる）：今日発売の番人に出た5枚をぴあの実ページで直した＝65958・68860・71919 の発売前の形の残りを外す（締切つきの枠は入っている）・60355 と 65427 沢田研二 愛知は予定枚数終了／抜き打ち＝30605 に伝統・68820 に東京\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n')
