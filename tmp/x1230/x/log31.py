# X 予約ずみの記録：動画の台帳と plan.md の頭に足す（12/31 発売・1回だけ）
import io, json
p = 'tmp/x_media_log.json'
d = json.loads(io.open(p, encoding='utf-8', newline='').read())
if any(r.get('file', '').endswith('oshinavi_1231_owarai_matome_x.mp4') for r in d['rows']):
    raise SystemExit('もう書いてある')
for post, f in (('mat02 まとめ お笑い（20:31）', 'oshinavi_1231_owarai_matome_x.mp4'), ('mat03 まとめ 音楽（20:46）', 'oshinavi_1231_jpop_matome_x.mp4')):
    d['rows'].append({'date': '2026-12-30', 'sale': '2026-12-31', 'post': post, 'media': 'video', 'file': 'tmp/video/matome1231x/' + f,
                      'note': '1晩3本・check_x_video 通過・すちこ「オッケー」（19:48ごろ・全文を見せたあと）・予約一覧で時刻を確かめた・OK待ちで時刻を45分うしろにずらした'})
io.open(p, 'w', encoding='utf-8', newline='').write(json.dumps(d, ensure_ascii=False, indent=1))
L = ('- 🐦✅ 12/30 X 3本（12/31 発売・tmp/x1230/x）＝すちこ「オッケー」→ 3本とも予約した（20:16 mat01 アクアパーク品川／20:31 mat02＋お笑い動画／20:46 mat03＋J-POP動画・予約一覧で時刻を確かめた）＝**もう予約しない** '
     '▶ 夜の push（今日2回目・最後）＝eed88d5a1272 を 19:50 に push した＝**今日はもう push しない** '
     '▶ CD さがし＝台帳で商品名を読んで本人のCDと確かめた名前に ok:true を付けてから apply（「ダウト」に「ノー・ダウト」が当たった）\n')
s = io.open('plan.md', encoding='utf-8', newline='').read()
i = s.index('\n') + 1
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s[:i] + L + s[i:])
io.open('tmp/x1230/x/msg_x31.txt', 'w', encoding='utf-8').write('12/30 夜の X 3本（12/31 発売）を予約した＝台帳・plan.md／CD のボタンは本人のCDと確かめた名前だけに付ける\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
print(len(d['rows']))
