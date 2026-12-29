import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'kk_end'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
    e = next(x for x in E if x['id'] == 57512); t = e['tickets'][0]
    if not t.get('url'): t['url'] = e['links']['pia']
    s, end, _ = C.locate(h); h = h[:s] + C.dump(E, True, '\r\n') + h[end:]
    assert '\r\r\n' not in h; io.open('index.html', 'w', encoding='utf-8', newline='').write(h); print(e['tickets'])
finally: os.remove(LK)
s = io.open('plan.md', encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
L = s.split(nl); i = next(k for k, l in enumerate(L) if l.startswith('- 🎤 12/29 こくちーずプロ'))
L[i] = ('- 🎤 ✅ 12/29 こくちーずプロ＝画面にボタンを足した ▶ 新着7件（74019 SHOGEN 岡崎・74020 佐藤弘道・74021〜74025）＋57512 ザ・ニュースペーパー札幌にボタン ▶ 「募集期間:〜締切」の形を読めず落としていた → 直した ▶ '
        '間違って入った 74018（双極性障害の例会＝「あきる」があきる野に当たった）は公開前に外した ▶ 名前は12/7〜12/19にもう一周読んであった（これからの183件のうち本物は数件＝残りは婚活・交流会など）→ 自動で入れるのは「名前が確か＋講演・公演の題」だけ（build_kokuchpro_entries の hold_reason）・外した分は skipped に残る ▶ '
        '二周目は 5501人目から＝夜の鎖の最後のままでよい（急がない）・公開は昼の push')
io.open('plan.md', 'w', encoding='utf-8', newline='').write(nl.join(L))
