import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
p = 'tools/build_kokuchpro_entries.py'
t = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
a = "    pe = at(per['end'], per.get('end_time'))" + nl
if 'まよなか0時' not in t:
    assert t.count(a) == 1
    t = t.replace(a, "    if per.get('end_time') == '0:00':        # まよなか0時の締切＝前の日いっぱい（2026-12-29）" + nl
        + "        prev = datetime.date(*map(int, per['end'].split('-'))) - datetime.timedelta(days=1)" + nl
        + "        per = dict(per, end=prev.isoformat(), end_time='23:59')" + nl + a)
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
def run(*a):
    r = subprocess.run([sys.executable, '-X', 'utf8', *a], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(a[0], r.returncode, r.stdout[-500:], r.stderr[-300:]); return r.returncode
assert run(p, '--selftest') == 0
assert run(p, 'tmp/x1229/kk_n/pick.json', '--out', 'tmp/x1229/kk_n/pick_built.json') == 0
b = json.load(io.open('tmp/x1229/kk_n/pick_built.json', encoding='utf-8'))
np = [e for e in b['entries'] if 'ザ・ニュースペーパー' in e['name']]; rest = [e for e in b['entries'] if e not in np]
assert len(np) == 1 and len(rest) == 5
for e in rest:
    if '八木' in e['name']: e['artist'] = 'サバンナ 八木真澄'
    if 'スピカ' not in e['name']: e['_genre'] = 'talkshow'
    e.pop('_review', None); print(json.dumps(e, ensure_ascii=False))
json.dump({'entries': rest}, io.open('tmp/x1229/kk_n/pick_put.json', 'w', encoding='utf-8'), ensure_ascii=False)
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'kk_put'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    assert run('tools/inject_kokuchpro.py', 'tmp/x1229/kk_n/pick_put.json', '--apply', '--report', 'tmp/x1229/kk_n/pick_inject.txt', '--cands', 'tmp/x1229/kk_n/pick_cands.txt') == 0
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
    for e in E:
        if e['id'] == 57512:
            assert e['date'] == '2027-04-03'; print('前', json.dumps(e, ensure_ascii=False))
            if not e['links'].get('kokuchpro'):
                e['links']['kokuchpro'] = np[0]['links']['kokuchpro']; e['tickets'] += np[0]['tickets']
            print('後', json.dumps(e, ensure_ascii=False))
        if e['id'] in (74019, 74020): e['_genre'] = 'talkshow'; e.pop('_review', None)
    s, end, _ = C.locate(h); h = h[:s] + C.dump(E, True, '\r\n') + h[end:]
    assert '\r\r\n' not in h; io.open('index.html', 'w', encoding='utf-8', newline='').write(h)
finally: os.remove(LK)
print(io.open('tmp/x1229/kk_n/pick_inject.txt', encoding='utf-8').read())
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8'); print(r.returncode, r.stdout[-300:])
print('gate_fields', subprocess.run([sys.executable, '-X', 'utf8', 'tools/gate_fields.py'], capture_output=True).returncode)
io.open('tmp/x1229/msg_kkpick.txt', 'w', encoding='utf-8').write('12/29（commit だけ・公開は昼）：こくちーずプロ＝「募集期間:〜締切」の形を読めるように直した・名前がたまたま当たった交流会などを自動で入れない関所・一周分183件から本物の講演など5件を新着へ・ザ・ニュースペーパー札幌にボタン・間違って入った 74018 を外した\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
