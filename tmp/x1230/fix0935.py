# -*- coding: utf-8 -*-
# 49224 の会期（配信 2/28 まで＝ぴあの表示）・68551 の枠の県 → 番人 → plan.md → commit（push しない・売り場は読まない）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8'); LK = 'tmp/x1112/index.lock'; D = 'tmp/x1230/'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix0935'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    a, z, E = C.locate(t); B = {e['id']: e for e in E}
    B[49224].update(date='2027-02-28', dateLabel='2027年2月14日(日)〜2027年2月28日(日) 東京 TFTホール 1000')
    e = B[68551]; assert e['prefecture'] == '東京'
    for k in e['tickets']:
        print('前', k['type'])
        k['type'] = re.sub(r'（(?!東京)((?:R9年 )?1/22[^）]*公演)）', r'（東京 \1）', k['type'], count=1)
        print('後', k['type'])
    out = t[:a] + C.dump(E, True, '\r\n') + t[z:]
    assert C.load(out) == E
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    P = [subprocess.Popen(c, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env) for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py'])]
    R = [p.communicate()[0].decode('utf-8', 'replace') for p in P]
finally:
    os.remove(LK)
print(P[0].returncode, R[0].strip()[-200:])
print('\n'.join(l for l in R[1].splitlines() if l.startswith('=== 集計') or re.match(r'  (?:[A-L]|P) id', l)))
if P[0].returncode:
    sys.exit(1)
ids = '5162,5459,6093,10434,28099,36480,40651,55333,55827,61460,61462,64223,65508,68505,68892,70985,71872,1401,3533,4690,35609,49224,49288,55855,60340,61790,62073,64146,66498,52442'
s = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
i = s.index(nl) + len(nl)
L = ('- 🌅 ✅ 12/30 ' + time.strftime('%H:%M') + ' rest29 all（ぴあ全体の締切）おわり 9:08（commit だけ）＝変わったカード 17枚・止まった49枚は足し算が別の控え（heal_ids.json）を読んで空振り → 正しい控え（heal_stale.json）で当て直した（union49.py・道具の noon29.py も直した）'
     ' ▶ 売り切れから発売中に戻った7枚（49288・55855・60340・61790・62073・64146・66498）は古い売り切れの枠を外した・1401 いきものがかり（ぴあ独占先行 〜1/5・会期 9/5 まで）・35609 ENPLEX（1/15・1/18 の回）・49224 オトメイト（配信）'
     ' ▶ **昼にぴあを読む時に照合する（鎖が動いている間は叩かない）**＝tools/reconcile_pia.py --ids ' + ids +
     ' ＝見る所：40651 の終わった2次受付に売り切れの印でよいか・4690 C&K 群馬の一般発売がまだあるか（取り直しは立見だけ）・52442 すみだ場所の車椅子席・1401 の会場の欄（新しい県の分）'
     ' ▶ 60992 スターダム 撮影会＝ぴあのページは消えた・もう「販売終了」の印あり＝触らない ▶ 後日の整理の「公演日が過ぎたカード」は 1,234枚に増えた') + nl
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s[:i] + L + s[i:])
io.open(D + 'msg_0935.txt', 'w', encoding='utf-8').write('12/30 朝（commit だけ・昼の push で公開）：49224 オトメイトの会期（配信 2/28 まで）・68551 の枠の県／plan.md にぴあ全体の締切の結果と昼の照合\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_0935.txt', 'index.html', 'plan.md', D + 'fix0935.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
print('commit', c.returncode, c.stderr[-200:], time.strftime('%H:%M'))
