# -*- coding: utf-8 -*-
# 12/24 昼 gate_today_started の4枚（発売時刻を過ぎたのに締切なし）
#  69225・69226 全日本プロレス：ヒールが締切つきの枠（〜2/22・〜2/19 23:59）を足したのに、もとの「12/24 10:00発売」の枠が残った（足し算で止まった分）→ もとの枠を外す（ぴあは一般発売1つだけ・係が読んだ）
#  69753 センダイガールズ大阪・71352 【当日引換券】伊勢正三：ぴあ「予定枚数終了」（係が読んだ＋mark_soldout の判定）→ 売り切れの印
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today4'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text)
    done = []
    for e in E:
        if e['id'] in (69225, 69226):
            keep = [t for t in e['tickets'] if not (t.get('startDate') == '2026-12-24' and t.get('type', '').endswith('12/24 10:00発売'))]
            assert len(keep) == len(e['tickets']) - 1 and any('〜' in t['type'] for t in keep), e['id']
            e['tickets'] = keep; done.append(e['id'])
        if e['id'] in (69753, 71352):
            for t in e['tickets']:
                if t.get('startDate') == '2026-12-24' and not t.get('soldout'):
                    t['soldout'] = True; t['soldoutSince'] = '2026-12-24'; done.append(e['id'])
    assert sorted(done) == [69225, 69226, 69753, 71352], done
    a, b, _ = C.locate(text)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:a] + C.dump(E, comp, '\r\n') + text[b:])
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
g = subprocess.run([sys.executable, 'tools/gate_today_started.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
h = io.open('index.html', encoding='utf-8', newline='').read()
print('直した', done, '番人', r.returncode, '描画失敗0' in r.stdout, '今日発売の番人', g.returncode, g.stdout.strip().splitlines()[:3], 'CRCRLF', h.count('\r\r\n'))
if r.returncode == 0 and '描画失敗0' in r.stdout and h.count('\r\r\n') == 0:
    io.open('tmp/x1224/msg_today4.txt', 'w', encoding='utf-8').write(
        '12/24 昼（commit だけ・夜の push で公開）：今日発売の番人の4枚＝69225・69226 全日本プロレス（大阪・高崎）の残った「12/24 10:00発売」の枠を外す（締切つきの枠はヒールで入っている）／69753 センダイガールズ大阪・71352 【当日引換券】伊勢正三＝ぴあ予定枚数終了 → 売り切れの印\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BYSMN7nd7NWgPZksK\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1224/msg_today4.txt', 'tmp/x1224/fix_today4.py'], capture_output=True, text=True)
    print('commit', c.returncode)
