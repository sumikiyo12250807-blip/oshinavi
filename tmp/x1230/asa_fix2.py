# -*- coding: utf-8 -*-
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C, gate_fields as GF
env = dict(os.environ, PYTHONIOENCODING='utf-8'); LK = 'tmp/x1112/index.lock'; D = 'tmp/x1230/'
IDS = (73520, 74075, 73913, 73914, 68551, 70779, 70780)   # 直したあと売り場の番人が一致した分
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'asa_fix2'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    a, z, E = C.locate(t); B = {e['id']: e for e in E}
    e = B[68551]; assert '18:00開演' in e['dateLabel']; e['dateLabel'] = e['dateLabel'].replace('18:00開演', '19:00開演')
    for k in B[58840]['tickets']:   # 売り場は「販売終了したチケットを表示」だけ＝売り切れとは書いていない
        k.update(soldout=True, saleEnded=True, soldoutSince='2026-12-30', saleEndedSince='2026-12-30')
    done = []
    for i in IDS:
        e = B[i]
        if e.get('genre') == 'new' and e.get('_genre') and not GF.artist_looks_like_title(e):
            e['genre'] = e['_genre']
            if 'フェス' in e['name'] and e['genre'] != 'fes':
                e['extraGenres'] = list(dict.fromkeys((e.get('extraGenres') or []) + ['fes']))
            done.append(e)
    out = t[:a] + C.dump(E, True, '\r\n') + t[z:]
    dn = {str(e['id']) for e in done}
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', out)
    kp = [q.strip() for q in mo.group(1).split(',') if q.strip() and q.strip() not in dn]
    out = out[:mo.start(1)] + ','.join(kp) + out[mo.end(1):]
    assert C.load(out) == E
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally:
    os.remove(LK)
io.open('logs/assigned_2026-12-30.md', 'a', encoding='utf-8').write('\n## 12/30 朝 売り場の今の状態に直してから振り分け %d件\n' % len(done) + ''.join('- id=%s %s → %s ／ %s\n' % (e['id'], e['name'], '＋'.join([e['genre']] + (e.get('extraGenres') or [])), e['tickets'][0]['url']) for e in done))
print('振り分けた', [(e['id'], e['genre']) for e in done], 'カード', len(E), '新着', len(kp))
P = [subprocess.Popen(c, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env) for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py'], [sys.executable, 'tools/gate_dup_cards.py'])]
R = [p.communicate()[0].decode('utf-8', 'replace') for p in P]
print(P[0].returncode, R[0].strip()[-330:]); print('\n'.join(l for l in R[1].splitlines() if l.startswith('=== 集計'))); print(R[2].strip()[-300:])
if P[0].returncode:
    sys.exit(1)
io.open(D + 'msg_asa.txt', 'w', encoding='utf-8').write(
    '12/30 朝の便（commit だけ・昼の push で公開）：止まっていた新着の直しと振り分けの追加 %d件（イープラス25・ほか）／6950 の会場に duo MUSIC EXCHANGE／66785 終わった公演を削除／58840 販売終了の印／期限切れの一覧の読み取りと assign30 の番号拾いの穴を直した\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n' % (25 + len(done)))
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_asa.txt', 'index.html', 'logs/assigned_2026-12-30.md', 'logs/removed_2026-12-30.md', D + 'parse_expired.py', D + 'assign30.py', D + 'ep_assign.py', D + 'asa_fix.py', D + 'asa_fix2.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
print('commit', c.returncode, c.stderr[-200:])
