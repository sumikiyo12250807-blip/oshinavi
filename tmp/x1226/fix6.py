# -*- coding: utf-8 -*-
import io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
A = '≪1／21通し券≫（1）大宮ネタとトーク「さあ、おじさんたちの授賞式、はじまるよ！」～おじさん同士で最優秀賞を贈り合うライブ～（2）「大宮ダンディ倶楽部」～大人カッコよく振る舞う60分～'
B = '≪1／29通し券≫（1）大宮ネタと企画「頭脳派 VS 肉体派～真の強者を決めるバトル！～」（2）緑の魔王VSスポーティートカゲ～大宮で生まれたキャラクタータイマンバトル～'
F = {66096: dict(name=A, artist=A), 67079: dict(name=B, artist=B), 73090: dict(name='やさしいズタイpresents「素敵渋谷九景 連夜」'),
     71917: None, 4838: dict(dateLabel='2026年12月27日(日) 東京 東京宝塚劇場', venue='東京宝塚劇場', prefecture='東京')}
LK = 'tmp/x1112/index.lock'


def run(a):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True); return r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')


while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix6'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); by = {e['id']: e for e in E}
    print(71917, by[71917]['name'], by[71917]['dateLabel'], by[71917]['links'])
    for i, d in F.items():
        if d:
            by[i].update(d)
    p, end, _ = C.locate(h); x = h[:p] + C.dump(E, True, '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
    print(run(['tools/fill_slot_pref.py', '--apply'])[1][-600:])
    print(run(['tools/compact_events.py', '--apply'])[1])
finally:
    os.remove(LK)
# U：シリーズ（通し券つき 51549）と、その1公演ずつのカード＝同じ公演で正しい。出演者で探す人のために両方残す
ok = json.load(io.open('tools/dupcd_ok.json', encoding='utf-8'))
ok += [x for x in ('2637456', '2637451') if x not in ok]
io.open('tools/dupcd_ok.json', 'w', encoding='utf-8').write(json.dumps(ok, ensure_ascii=False) + '\n')
r = run(['tools/gate_fields.py'])
print('\n'.join(l for l in r[1].splitlines() if l.startswith(('  C ', '  U', '  D', '  I', '  L', '===')) or (l.startswith('  H') and '43607' not in l)))
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True); print(r.returncode, r.stdout.decode('utf-8', 'replace'))
