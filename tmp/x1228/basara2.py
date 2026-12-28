# TIGET 550445（BASARA 1/31 の予約）を売り場から読んで 68889 に足す（公式 basarapw.com のページに載っている売り場）
import io, os, sys, time, json
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C, tiget_harvest as TH, build_tiget_entries as B
sys.stdout = io.open('tmp/x1228/basara2.txt', 'w', encoding='utf-8')
d = TH.parse_event(TH.fetch('https://tiget.net/events/550445'), 550445)
e, why = B.build(d, '2026-12-28'); print(why); print(json.dumps(e, ensure_ascii=False)[:1500])
assert e and e['date'] == '2027-01-31' and '高島平' in (e.get('venue') or '') and e['tickets']
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'basara2'); os.close(fd); break
    except FileExistsError:
        if time.strftime('%H:%M') >= '16:58': sys.exit('鍵が空かない')
        time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, b, E = C.locate(s); k = next(x for x in E if x['id'] == 68889)
    assert not any('550445' in (q.get('url') or '') for q in k['tickets'])
    for q in e['tickets']:
        q.setdefault('url', 'https://tiget.net/events/550445'); k['tickets'].append(q)
    s = s[:a] + C.dump(E, True, '\r\n') + s[b:]; assert '\r\r\n' not in s
    with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(s)
finally: os.remove(LK)
print([(q['type'], q['url']) for q in k['tickets']])
io.open('tmp/x1228/msg_basara.txt', 'w', encoding='utf-8').write('''12/28 夕方（commit だけ・夜の push で公開）：イープラスの照合で売り切れの印と締切を合わせた分（noon28）・BASARA 1/31 高島平の2枚を1枚に（公式で同じ大会と確かめた・TIGET の予約も足した）・X 12/29 発売の下書き

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm48PYyMDuo3e4L16PmC
''')
