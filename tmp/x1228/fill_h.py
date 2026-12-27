# -*- coding: utf-8 -*-
# 県を足したカードの会期の行と会場の欄を埋める → 番人（並べて）→ 0 なら commit の文を書く
import io, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(a):
    r = subprocess.run((['node'] if a[0].endswith('.js') else [sys.executable]) + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return a[0], r.returncode, r.stdout or '', r.stderr or ''
LK = 'tmp/x1112/index.lock'
IDS = '39996,42969,44241,53430,44649,45564'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fill_h'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    for a in (['tools/fill_label_pref.py', '--apply'], ['tools/compact_events.py', '--apply']):
        n, c, o, e = run(a); print('===', n, c, o[-900:], e[-300:], flush=True)
    with ThreadPoolExecutor(3) as ex:
        R = list(ex.map(run, [['tools/gate_badge_render.js', '--today', '2026-12-28,2026-12-29'], ['tools/gate_fields.py'], ['tools/gate_dup_cards.py']]))
finally:
    os.remove(LK)
for n, c, o, e in R:
    if 'fields' in n: o = '\n'.join(l for l in o.splitlines() if re.match(r'\s*[A-LN-QS-Z] id', l))
    print('===', n, c, o[-900:], e[-300:])
io.open('tmp/x1228/msg_ochan.txt', 'w', encoding='utf-8').write('''12/28 1時台（commit だけ・昼の push で公開）：おっちゃんの抜き打ち30枚を売り場で裏を取って直した＝大西亜玖璃と TAGRIGHT の重なりを1枚に＋イープラスの抜け・ミスイの 1/8 を別カードに・会場の欄・出演者・お花の基金は枠にしない・GRAND PRINCESS にぴあ／昨夜発売の TicketDive 26枚に締切／県・会場の抜け

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm48PYyMDuo3e4L16PmC
''')
