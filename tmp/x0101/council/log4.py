# X の予約と、名前のページの直しを記録（1回だけ回す）
import io, json
p = 'C:/Users/user/oshinavi/tmp/x_media_log.json'; raw = io.open(p, encoding='utf-8', newline='').read(); D = json.loads(raw)
K = [k for k, v in D.items() if isinstance(v, list) and v and isinstance(v[-1], dict) and 'sale' in v[-1]]; assert len(K) == 1, K
L = D[K[0]]; assert not any(e.get('sale') == '2027-01-02' for e in L)
N = '1晩3本・check_x_video 通過・すちこ「オッケー」（全文を見せたあと）・予約一覧で動画の印と時刻を確かめた'
L += [{'date': '2027-01-01', 'sale': '2027-01-02', 'post': 'mat02 まとめ お笑い（19:46）', 'media': 'video', 'file': 'Downloads/oshinavi_0102_owarai_matome_x.mp4', 'note': N},
      {'date': '2027-01-01', 'sale': '2027-01-02', 'post': 'mat03 まとめ アイドル・J-POP（20:01）', 'media': 'video', 'file': 'tmp/video/matome0102x/oshinavi_0102_jpop_matome_x.mp4', 'note': N}]
t = json.dumps(D, ensure_ascii=False, indent=1); io.open(p, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n') if '\r\n' in raw else t)
p = 'C:/Users/user/oshinavi/plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
a = '- 🔎 1/1 17時ごろ すちこの決定'; assert s.count(a) == 1 and '✅ 1/1 すちこ「オッケー」' not in s
i = s.index(a)
s = s[:i] + '- ✅ 1/1 すちこ「オッケー」＝①今夜の X 3本を予約した（19:31・19:46 お笑い動画・20:01 J-POP 動画＝予約一覧で3本とも時刻と動画を確かめた・18:47 の目覚ましが鳴っても予約し直さない）②名前のページの先頭に先の締切（tools/build_artist_pages.py の soon_end・全部作り直した・夜19:45 の push で公開）▶ すちこ「推しナビで見るのボタンの姐さんを消して ボタンだけにして」＝img/btn_oshinavi_see.png に替えた（すちこ「わたしは姐さんが好きだけど、ジェンダー問題は根深いからね」）' + nl + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
m = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md'; t = io.open(m, encoding='utf-8').read(); a = '（キャラ入りには戻さない'; assert t.count(a) == 1
io.open(m, 'w', encoding='utf-8').write(t.replace(a, '（わけ＝同日すちこ「わたしは姐さんが好きだけど、ジェンダー問題は根深いからね」・言われたのはこのボタンだけ＝動画などほかの姐さんは勝手に外さない・キャラ入りには戻さない'))
m = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_council_0101.md'; t = io.open(m, encoding='utf-8').read(); a = '- マイ推し・カレンダー・友だちに送るは'; assert t.count(a) == 1
io.open(m, 'w', encoding='utf-8').write(t.replace(a, '- ✅ 1/1 すちこ「オッケー」＝①先の締切を名前のページの先頭に（やった・1/1 夜の push で公開）→ 効いたかは Search Console の名前のページのクリックで見る\n' + a)); print('ok')
