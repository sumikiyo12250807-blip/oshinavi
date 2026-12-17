# -*- coding: utf-8 -*-
# 12/17 おっちゃんの抜き打ち（13:33 版）を係が売り場の生のページで裏取り（verify.md・🔴2🟠7✅3）→ 本当にズレていた分だけ直す（鍵の中）→ 番人 → commit
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
out = io.open('tmp/x1217/ochan/fix.txt', 'w', encoding='utf-8')
def addart(e, names):
    a = e.get('artist') or ''
    parts = [x for x in a.split('／') if x]
    for n in names:
        if n not in parts:
            parts.append(n)
    e['artist'] = '／'.join(parts)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan_fix'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
n = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    for e in E:
        i = e['id']; T = e.get('tickets', [])
        if i == 66795:   # ワンブレンダー 予約は 12/24 23:59 まで
            for t in T:
                if t['type'].endswith('発売〜12/25'):
                    t['type'] = t['type'][:-len('〜12/25')] + '〜12/24 23:59'; t['date'] = '2026-12-24'; n += 1
        elif i == 36118:  # 四星球 ふざけてナイト：ぴあの一般の枠・出演
            if not any('一般発売' in t['type'] for t in T):
                T.append({'type': '一般発売（徳島 R9年 2/21公演）〜2/20 23:59', 'date': '2027-02-20', 'url': 'https://t.pia.jp/pia/event/event.do?eventCd=2638094'}); n += 1
            addart(e, ['四星球', 'や団', 'ニッポンの社長', 'THE 春夏秋冬']); n += 1
        elif i == 731:    # ビレッジマンズストア：秋田・八戸の共演 赤飯・SBE（アルカラは 3/5 新宿LOFT）
            e['artist'] = 'ビレッジマンズストア／赤飯／SBE／アルカラ'; n += 1
        elif i in (45560, 54035):  # e+ 当日券は 12/17 18:00 まで
            for t in T:
                if '(当日券価格)' in t['type'] and t['type'].endswith('12/17 0:00発売'):
                    t['type'] = t['type'][:-len('12/17 0:00発売')] + '〜12/17 18:00'; t['date'] = '2026-12-17'; n += 1
            if i == 45560:
                e['artist'] = '白浜マリンガールズ／山空未波／木内翔也'; n += 1
        elif i == 54130:  # ジョン・ウィリアムズ（e+）出演
            e['artist'] = 'ジョン・ウィリアムズ／ニコラス・バック／東京フィルハーモニー交響楽団／別所哲也'; n += 1
        elif i in (68793, 68794):  # LOVE♡NECT 予約は 1/24 12:00 まで
            for t in T:
                if t['type'].endswith('発売〜1/24'):
                    t['type'] = t['type'] + ' 12:00'; n += 1
        elif i == 44574:  # 山中さわお 札幌の対バン 怒髪天
            addart(e, ['ELPIS', '怒髪天']); n += 1
        elif i == 67548:  # feelNEO（新着）：県・開演・締切・O.A
            e['prefecture'] = '岡山'
            for t in T:
                t['type'] = t['type'].replace('（R9年 1/16公演）', '（岡山 R9年 1/16 12:45公演）')
                if t['type'].startswith('一般先着') and t['type'].endswith('12/17 21:30発売'):
                    t['type'] += '〜1/15 23:59'
            n += 1
        if i in (66795, 36118, 731, 45560, 54035, 54130, 68793, 68794, 44574, 67548):
            out.write('%d %s ｜ %s\n' % (i, e.get('artist'), [t['type'] for t in T]))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r1 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
r2 = subprocess.run([sys.executable, 'tools/gate_fields.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
out.write('直した %d・画面の番人 %s %s\ngate_fields rc %d %s\n' % (n, ok, r1.stdout.strip()[-160:], r2.returncode, r2.stdout.strip()[-300:]))
if ok:
    io.open('tmp/x1217/ochan/msg.txt', 'w', encoding='utf-8').write(
        '12/17 おっちゃんの抜き打ち（13:33 版）の直し（commit だけ・夜の push）＝係が売り場の生のページで裏を取った分だけ：66795 ワンブレンダー 締切 12/24 23:59・36118 四星球 ぴあの一般（〜2/20）と出演・731 ビレッジマンズストア 秋田・八戸の赤飯／SBE・45560／54035 e+ 当日券 〜12/17 18:00・54130 ジョン・ウィリアムズの出演・68793／68794 LOVE♡NECT 〜1/24 12:00・44574 山中さわお 怒髪天・67548 feelNEO 岡山 12:45 〜1/15 23:59（果てない・理想の少女・白隠はカードが正しかった）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CZkkEtgxyNX1PUCG3\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1217/ochan/msg.txt', 'index.html', 'tmp/x1217/ochan/brief.md', 'tmp/x1217/ochan/verify.md', 'tmp/x1217/ochan/fix.py', 'tmp/x1217/ochan/fix.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('commit rc %d\n' % c.returncode)
out.close()
print('ok', n, ok)
